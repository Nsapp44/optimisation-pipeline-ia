#!/usr/bin/env python3
"""Hook SessionStart : injecte un court état git (branche, worktree, non commité, en ligne...).
Ne plante jamais : toute erreur = ligne omise ; hors dépôt = sortie vide, code 0."""
import json
import os
import subprocess
import sys


def git(cwd, *args):
    try:
        r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True,
                           timeout=5, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            return None
        return r.stdout.strip()
    except Exception:
        return None


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    cwd = data.get("cwd") or os.getcwd()
    if not os.path.isdir(cwd):
        return
    if git(cwd, "rev-parse", "--is-inside-work-tree") != "true":
        try:
            noms = os.listdir(cwd)
        except Exception:
            return
        if any(n == "DERNIERE_VERSION.md" or n.lower().startswith("maquette") for n in noms):
            sys.stdout.write(json.dumps({"hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": "DOSSIER DE MAQUETTE SANS GIT : git init avant toute écriture"}}))
        return

    lines = []
    branche = git(cwd, "branch", "--show-current") or ""
    if not branche:
        branche = "(HEAD détachée)"
    gd = git(cwd, "rev-parse", "--git-dir")
    gc = git(cwd, "rev-parse", "--git-common-dir")
    wt = None
    if gd and gc:
        try:
            wt = os.path.realpath(os.path.join(cwd, gd)) != os.path.realpath(os.path.join(cwd, gc))
        except Exception:
            wt = None
    l1 = "ÉTAT GIT (hook) : branche " + branche
    if wt is not None:
        l1 += " ; worktree de l'app : " + ("oui" if wt else "non")
    lines.append(l1)

    base = None
    for cand in ("master", "main"):
        if git(cwd, "rev-parse", "--verify", "--quiet", "refs/heads/" + cand):
            base = cand
            break

    if base and branche != base:
        n = git(cwd, "rev-list", "--count", base + "..HEAD")
        if n is not None:
            lines.append("%s commit(s) hors %s ; travail validé = fusion dans %s à chaque OK (rangeur)." % (n, base, base))

    st = git(cwd, "status", "--porcelain")
    if st is not None:
        n = len([x for x in st.splitlines() if x.strip()])
        lines.append("Fichiers non commités : %d" % n)

    if base:
        ref = git(cwd, "for-each-ref", "--format=%(upstream:short) %(upstream:track)", "refs/heads/" + base)
        if ref is not None:
            if not ref.strip():
                lines.append("En ligne : pas de dépôt en ligne.")
            else:
                url = None
                remote = ref.split("/")[0].split()[0]
                url = git(cwd, "remote", "get-url", remote)
                local = False
                if url:
                    u = url.strip()
                    if not ("://" in u and not u.lower().startswith("file://")) and not (
                            "@" in u.split(":")[0] and ":" in u):
                        local = True
                if local:
                    lines.append("En ligne : remote local (pas en ligne).")
                else:
                    import re
                    m = re.search(r"ahead (\d+)", ref)
                    if m:
                        lines.append("En ligne : %s commit(s) validés pas en ligne." % m.group(1))
                    else:
                        lines.append("En ligne : à jour en ligne.")

    if base:
        nm = git(cwd, "branch", "--no-merged", base, "--format=%(refname:short)")
        if nm is not None:
            noms = [x.strip() for x in nm.splitlines() if x.strip()]
            if noms:
                s = "Branches non fusionnées dans %s : %d (%s%s)" % (
                    base, len(noms), ", ".join(noms[:3]), ", ..." if len(noms) > 3 else "")
                lines.append(s)
        tag = git(cwd, "describe", "--tags", "--match", "valide-*", "--abbrev=0", base)
        if tag:
            lines.append("Dernière étiquette valide : " + tag)

    out = {"hookSpecificOutput": {"hookEventName": "SessionStart",
                                  "additionalContext": "\n".join(lines[:6])}}
    sys.stdout.write(json.dumps(out))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
