#!/usr/bin/env python3
"""Hook UserPromptSubmit + Stop : « finir la file » (jour ET nuit, toujours actif, plus de drapeau).

UserPromptSubmit : remet a 0 le compteur de relances de la session.
Stop : sauf echappatoire (derniere reponse contient une ligne « FIN : <raison> » ; « NUIT : » accepte
aussi) ou pop-up AskUserQuestion en attente (dernier message assistant du transcript) -> block
(max 4 fois par session, garde anti-boucle). Dossier compteurs : NUIT_DIR (tests) sinon ~/.claude/nuit.
"""
import json
import os
import re
import sys
import time
import traceback
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
NUIT = os.environ.get("NUIT_DIR") or os.path.join(os.path.expanduser("~"), ".claude", "nuit")
FLAG = os.path.join(NUIT, "actif.json")
MAX = 4
REASON = ("Finir la file (jour et nuit) : tant qu'il reste du travail dans la file de SUIVI.md, "
          "enchaîne le point suivant (questions non bloquantes : section Questions en attente, "
          "option la plus sûre, on continue). Arrêt légitime seulement si : file vide (pose alors un pop-up « qu'est-ce qu'on fait maintenant ? »), agent ou "
          "tâche de fond en cours SEULEMENT si plus aucune tâche indépendante dans la file (sinon enchaîne-les pendant qu'il tourne ; sa fin te relance), question bloquante posée par pop-up "
          "AskUserQuestion, blocage réel qui exige l'utilisateur, ou quota presque épuisé. Dans ce cas "
          "écris une ligne qui commence par « FIN : » avec la raison, puis finis le tour.")


def norm(s):
    s = unicodedata.normalize("NFD", s.replace("’", "'"))
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def rm(p):
    try:
        os.remove(p)
    except OSError:
        pass


def cpt_path(data):
    sid = re.sub(r"[^A-Za-z0-9_.-]", "_", str(data.get("session_id") or "inconnue"))
    return os.path.join(NUIT, sid + ".cpt")


def derniere_reponse(data):
    m = data.get("last_assistant_message")
    if isinstance(m, str) and m.strip():
        return m
    path = data.get("transcript_path")
    if not path or not os.path.isfile(path):
        return ""
    last = ""
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                o = json.loads(line)
            except Exception:
                continue
            if not isinstance(o, dict):
                continue
            msg = o.get("message") if isinstance(o.get("message"), dict) else o
            if o.get("type") != "assistant" and msg.get("role") != "assistant":
                continue
            c = msg.get("content")
            if isinstance(c, list):
                c = "\n".join(b.get("text", "") for b in c
                              if isinstance(b, dict) and b.get("type") == "text")
            if isinstance(c, str) and c.strip():
                last = c
    return last


def popup_en_attente(data):
    path = data.get("transcript_path")
    if not path or not os.path.isfile(path):
        return False
    last = None
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    o = json.loads(line)
                except Exception:
                    continue
                if not isinstance(o, dict):
                    continue
                msg = o.get("message") if isinstance(o.get("message"), dict) else o
                if o.get("type") == "assistant" or msg.get("role") == "assistant":
                    last = msg.get("content")
    except OSError:
        return False
    if isinstance(last, list):
        return any(isinstance(b, dict) and b.get("type") == "tool_use"
                   and b.get("name") == "AskUserQuestion" for b in last)
    return False


def prompt(data):
    rm(cpt_path(data))


def stop(data):
    cp = cpt_path(data)
    rep = norm(derniere_reponse(data))
    if re.search(r"(^|\n)\s*\W*(fin|nuit)\s*:", rep) or popup_en_attente(data):
        rm(cp)
        return
    try:
        with open(cp, encoding="utf-8") as f:
            n = int(f.read().strip() or 0)
    except (OSError, ValueError):
        n = 0
    if n >= MAX:
        return
    os.makedirs(NUIT, exist_ok=True)
    with open(cp, "w", encoding="utf-8") as f:
        f.write(str(n + 1))
    sys.stdout.write(json.dumps({"decision": "block", "reason": REASON}))


def log():
    try:
        with open(os.path.join(ICI, "_nuit_erreurs.log"), "a", encoding="utf-8", newline="\n") as f:
            exc = traceback.format_exc().strip().splitlines()
            f.write("%s %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"),
                                 " / ".join(x.strip() for x in exc[-3:])))
    except Exception:
        pass


def main():
    data = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    ev = data.get("hook_event_name")
    if ev == "UserPromptSubmit":
        prompt(data)
    elif ev == "Stop":
        stop(data)


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        log()
    sys.exit(0)
