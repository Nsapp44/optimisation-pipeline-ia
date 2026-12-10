#!/usr/bin/env python
"""Hook Stop : rappelle les fichiers modifies par la session (Edit/Write/NotebookEdit)
et non commites. Non bloquant : une seule relance (stop_hook_active => silence).
Ne plante jamais : toute exception => sortie vide, code 0."""
import json
import os
import subprocess
import sys
import time

MAX_FILES = 50
MAX_LISTED = 8
TOOLS = {"Edit", "Write", "NotebookEdit"}
EXCLUDED_PARTS = {"scratchpad", "temp"}


def norm(p):
    return os.path.normcase(os.path.normpath(p))


def excluded(p):
    parts = [x.lower() for x in norm(p).replace("/", "\\").split("\\")]
    return any(x in EXCLUDED_PARTS for x in parts)


def git(args, cwd=None, timeout=5):
    r = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, timeout=timeout,
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    return r.returncode, r.stdout.decode("utf-8", "replace")


def collect(transcript_path):
    seen = {}
    with open(transcript_path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                obj = json.loads(line)
            except Exception:
                continue
            msg = obj.get("message") if isinstance(obj, dict) else None
            content = msg.get("content") if isinstance(msg, dict) else None
            if not isinstance(content, list):
                continue
            for b in content:
                if not isinstance(b, dict) or b.get("type") != "tool_use":
                    continue
                if b.get("name") not in TOOLS:
                    continue
                fp = (b.get("input") or {}).get("file_path") or (b.get("input") or {}).get("notebook_path")
                if isinstance(fp, str) and fp:
                    seen[norm(fp)] = fp
    return list(seen.values())[-MAX_FILES:]


def debut_session(tp):
    """Date de creation du transcript = debut de la session (repli : None)."""
    try:
        return os.path.getctime(tp)
    except OSError:
        return None


def entree_status(ln):
    """Ligne de git status --porcelain -> chemin relatif (ou None)."""
    if len(ln) <= 3:
        return None
    ch = ln[3:].strip()
    if " -> " in ch:
        ch = ch.split(" -> ", 1)[1]
    return ch.strip('"')


def main():
    t0 = time.time()
    data = json.load(sys.stdin)
    if data.get("stop_hook_active"):
        return
    tp = data.get("transcript_path")
    if not tp or not os.path.isfile(tp):
        return
    debut = debut_session(tp)
    files = [p for p in collect(tp) if not excluded(p)]
    mine = {norm(p) for p in files}
    repos = {}

    def ajoute(d, f=None):
        while d and not os.path.isdir(d):
            nd = os.path.dirname(d)
            if nd == d:
                return
            d = nd
        if not d:
            return
        rc, out = git(["-C", d, "rev-parse", "--show-toplevel"])
        if rc != 0 or not out.strip():
            return
        repos.setdefault(norm(out.strip()), (out.strip(), []))
        if f:
            repos[norm(out.strip())][1].append(f)

    cwd = data.get("cwd")
    if isinstance(cwd, str) and cwd:
        ajoute(cwd)
    for p in files:
        if time.time() - t0 > 4:
            break
        ajoute(os.path.dirname(p), p)
    for key, (root, fl) in repos.items():
        if time.time() - t0 > 4:
            break
        rc, out = git(["-C", root, "status", "--porcelain"])
        if rc != 0:
            continue
        pending = []
        for ln in out.splitlines():
            rel = entree_status(ln)
            if not rel:
                continue
            full = os.path.join(root, rel.replace("/", os.sep))
            garde = norm(full) in mine
            if not garde and debut is not None:
                try:
                    garde = os.path.getmtime(full) >= debut
                except OSError:
                    garde = False
            if garde:
                pending.append(rel)
        if not pending:
            continue
        shown = pending[:MAX_LISTED]
        lst = ", ".join(shown) + (", ..." if len(pending) > MAX_LISTED else "")
        reason = ("GIT FIN DE TOUR (hook) : %d fichier(s) modifie(s) depuis le debut de la session "
                  "et pas commites : %s (depot %s). "
                  "Commite-les proprement (seulement les tiens), ou dis dans ton rapport pourquoi ils restent. "
                  "Ne rien pousser en ligne." % (len(pending), lst, root))
        print(json.dumps({"decision": "block", "reason": reason}))
        return


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        pass
    sys.exit(0)
