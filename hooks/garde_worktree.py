#!/usr/bin/env python3
"""Hook PreToolUse : empeche de perdre du travail reste dans un worktree/branche non fusionne.

Entree : JSON sur stdin. Sortie : JSON deny sur stdout si probleme, sinon silence.
Toute erreur = sortie 0 silencieuse + ligne dans _garde_worktree_erreurs.log.
"""
import json
import os
import re
import subprocess
import sys
import traceback
from datetime import datetime

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_garde_worktree_erreurs.log")
SESSION_TOOLS = {
    "mcp__ccd_session_mgmt__delete_session",
    "mcp__ccd_session_mgmt__archive_session",
    "mcp__ccd_host__clean_up_worktrees",
    "mcp__ccd_host__discard_kept_worktree",
}
SHELL_TOOLS = {"Bash", "PowerShell"}
DANGER_RE = re.compile(
    r"git\s+worktree\s+(remove|prune)\b|git\s+branch\s+(-D\b|--delete\s+--force\b|--force\s+--delete\b)"
)
MAX_LINES = 12
PUSH_RE = re.compile(
    r"(?<![\w-])git(?:\s+-C\s+(\"[^\"]*\"|'[^']*'|\S+)|\s+-c\s+\S+|\s+--[\w-]+(?:=\S+)?)*\s+push\b"
)
QUOTE_START_RE = re.compile(r"^\s*(echo|write-host|write-output|printf)\b|^\s*#", re.I)


def log_err(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write("%s %s\n" % (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg.replace("\n", " | ")))
    except Exception:
        pass


def git(args, cwd=None):
    """Retourne (code, stdout). Leve en cas de timeout."""
    cmd = ["git"] + (["-C", cwd] if cwd else []) + args
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=10)
    return r.returncode, r.stdout


def is_repo(d):
    if not d or not os.path.isdir(d):
        return False
    code, out = git(["rev-parse", "--git-common-dir"], d)
    return code == 0 and bool(out.strip())


def common_dir(d):
    code, out = git(["rev-parse", "--git-common-dir"], d)
    p = out.strip()
    if not os.path.isabs(p):
        p = os.path.join(d, p)
    return os.path.normcase(os.path.realpath(p))


def main_branch(d):
    for b in ("master", "main"):
        code, _ = git(["show-ref", "--verify", "--quiet", "refs/heads/" + b], d)
        if code == 0:
            return b
    return None


def count_ahead(d, base, ref):
    code, out = git(["rev-list", "--count", "%s..%s" % (base, ref)], d)
    if code != 0:
        return 0
    return int(out.strip() or 0)


def list_worktrees(d):
    code, out = git(["worktree", "list", "--porcelain"], d)
    if code != 0:
        return []
    wts, cur = [], None
    for line in out.splitlines():
        if line.startswith("worktree "):
            cur = {"path": line[9:].strip(), "branch": None, "head": None, "detached": False}
            wts.append(cur)
        elif cur is not None:
            if line.startswith("branch "):
                cur["branch"] = line[7:].strip()
            elif line.startswith("HEAD "):
                cur["head"] = line[5:].strip()
            elif line.strip() == "detached":
                cur["detached"] = True
    return wts


def short(ref):
    return ref[len("refs/heads/"):] if ref and ref.startswith("refs/heads/") else ref


def targeted_branches(cmd):
    """Noms de branches vises par git branch -D / --delete --force."""
    names = set()
    for m in re.finditer(r"git\s+branch\s+([^;&|\n]*)", cmd):
        toks = m.group(1).split()
        if not any(t in ("-D", "--delete") or t.startswith("-D") for t in toks):
            continue
        for t in toks:
            if not t.startswith("-"):
                names.add(t.strip("'\""))
    return names


def worktree_paths_in_cmd(cmd):
    paths = []
    for m in re.finditer(r"git\s+worktree\s+remove\s+([^;&|\n]*)", cmd):
        for t in m.group(1).split():
            if t.startswith("-"):
                continue
            paths.append(t.strip("'\""))
            break
    return paths


def check_repo(d, case, cmd, problems, seen):
    key = common_dir(d)
    if key in seen:
        return
    seen.add(key)
    base = main_branch(d)
    if not base:
        return
    reported_refs = set()
    wts = list_worktrees(d)
    for i, wt in enumerate(wts):
        p = wt["path"]
        if not os.path.isdir(p):
            continue
        # le worktree principal (1er) est le depot lui-meme : son etat sale est normal
        if i > 0:
            code, out = git(["status", "--porcelain"], p)
            if code == 0 and out.strip():
                problems.append("%s : fichiers non commites" % p)
        ref = wt["branch"] or wt["head"]
        if ref:
            n = count_ahead(d, base, ref)
            if n > 0:
                label = short(wt["branch"]) if wt["branch"] else "HEAD detache"
                problems.append("%s (%s) : %d commits hors %s" % (p, label, n, base))
                reported_refs.add(ref)
    # toutes les branches locales (pas seulement claude/*)
    code, out = git(["for-each-ref", "--format=%(refname)", "refs/heads/"], d)
    if code != 0:
        return
    targets = targeted_branches(cmd) if case == 2 else None
    for ref in out.split():
        if ref in reported_refs or short(ref) == base:
            continue
        if case == 2 and short(ref) not in targets and ref not in targets:
            continue
        n = count_ahead(d, base, ref)
        if n > 0:
            problems.append("branche %s : %d commits hors %s" % (short(ref), n, base))


def deny(problems):
    lines = problems[:MAX_LINES]
    if len(problems) > MAX_LINES:
        lines[-1] = "... et %d autres" % (len(problems) - MAX_LINES + 1)
    reason = ("Travail non fusionné dans master :\n" + "\n".join("- " + l for l in lines) +
              "\nCommite et fusionne dans master d'abord (ou pop-up à l'utilisateur). "
              "Rien n'est perdu tant que ce n'est pas fait.")
    sys.stdout.write(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason}}))
    sys.stdout.flush()


def find_push(cmd):
    """Retourne (True, dossier_ou_None) si un git push est present hors echo/commentaire."""
    for seg in re.split(r"&&|\|\||[;&|\n]", cmd):
        if QUOTE_START_RE.match(seg):
            continue
        m = PUSH_RE.search(seg)
        if m:
            d = m.group(1)
            return True, (d.strip("'\"") if d else None)
    return False, None


FORCE_RE = re.compile(r"(^|\s)(-f|--force\S*|--mirror|--delete|-d|--prune)(\s|$)|\s\+\S")


def only_sauvegarde(cmd):
    """Vrai si chaque git push de la commande va vers le remote sauvegarde, sans forcer
    (l'utilisateur 11/12 : en privé, autorisé une fois pour toutes ; prod/origin/forcé restent demandés)."""
    found = False
    for seg in re.split(r"&&|\|\||[;&|\n]", cmd):
        if QUOTE_START_RE.match(seg):
            continue
        m = PUSH_RE.search(seg)
        if not m:
            continue
        found = True
        rest = seg[m.end():]
        args = [a for a in rest.split() if not a.startswith("-")]
        if not args or args[0] != "sauvegarde" or FORCE_RE.search(rest):
            return False
    return found


def ask_push(cmd, cwd):
    _, d = find_push(cmd)
    d = d or cwd
    if not os.path.isabs(d):
        d = os.path.join(cwd, d)
    try:
        r = subprocess.run(["git", "-C", d, "rev-list", "--count", "@{u}..HEAD"],
                           capture_output=True, text=True, timeout=5)
        n = r.stdout.strip() if r.returncode == 0 and r.stdout.strip().isdigit() else "nombre inconnu de"
    except Exception:
        n = "nombre inconnu de"
    reason = ("Mise en ligne (git push) : l'utilisateur doit avoir dit « mets en ligne ». "
              "%s commit(s) de master pas encore en ligne." % n)
    sys.stdout.write(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": reason}}))
    sys.stdout.flush()


def run():
    data = json.loads(sys.stdin.read() or "{}")
    tool = data.get("tool_name", "")
    ti = data.get("tool_input") or {}
    cwd = data.get("cwd") or os.getcwd()
    cmd = ""
    if tool in SESSION_TOOLS:
        case = 1
    elif tool in SHELL_TOOLS:
        cmd = str(ti.get("command", ""))
        if not DANGER_RE.search(cmd):
            if find_push(cmd)[0] and not only_sauvegarde(cmd):
                ask_push(cmd, cwd)
            return
        case = 2
    else:
        return
    dirs = [cwd]
    if case == 2:
        for p in worktree_paths_in_cmd(cmd):
            if not os.path.isabs(p):
                p = os.path.join(cwd, p)
            dirs.append(p)
    problems, seen = [], set()
    for d in dirs:
        if is_repo(d):
            check_repo(d, case, cmd, problems, seen)
    if problems:
        deny(problems)
    elif case == 2 and find_push(cmd)[0]:
        ask_push(cmd, cwd)


if __name__ == "__main__":
    try:
        run()
    except Exception:
        log_err(traceback.format_exc())
    sys.exit(0)
