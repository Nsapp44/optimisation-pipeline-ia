#!/usr/bin/env python
"""Hook PreToolUse sur Agent : rappel NON bloquant (jamais de deny).
Si SUIVI.md du cwd a au moins 2 lignes ⬜ dans « File des demandes », rappelle de lancer les
demandes independantes dans le meme message (parallele) ou d'ecrire « sequentiel : meme fichier X ».
Ne plante jamais : toute erreur -> sortie vide, code 0."""
import json
import os
import re
import sys


def compte(suivi):
    with open(suivi, encoding="utf-8", errors="replace") as f:
        lignes = f.read().splitlines()
    dedans, n = False, 0
    for l in lignes:
        if re.match(r"^#{1,6}\s", l):
            dedans = "file des demandes" in l.lower()
            continue
        if dedans and "\u2b1c" in l:
            n += 1
    return n


def main():
    data = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    if not isinstance(data, dict):
        return
    if data.get("tool_name") not in (None, "", "Agent", "Task"):
        return
    cwd = data.get("cwd") or os.getcwd()
    from suivi_courant import suivi_courant
    suivi = suivi_courant(cwd)
    if not suivi:
        return
    n = compte(suivi)
    if n >= 2:
        msg = ("file : %d demandes \u2b1c ; lancer aussi les ind\u00e9pendantes dans le m\u00eame message, "
               "ou \u00e9crire s\u00e9quentiel : m\u00eame fichier X" % n)
        sys.stdout.write(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse", "additionalContext": msg}}))


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        pass
    sys.exit(0)
