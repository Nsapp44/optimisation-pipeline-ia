#!/usr/bin/env python3
"""Hook UserPromptSubmit + Stop : « finir la file » (jour ET nuit, toujours actif, plus de drapeau).

UserPromptSubmit : remet a 0 le compteur de relances de la session.
Stop : sauf echappatoire (derniere reponse contient une ligne « FIN : <raison> » ; « NUIT : » accepte
aussi) ou pop-up AskUserQuestion en attente (dernier message assistant du transcript) -> block
(max 4 fois par session, garde anti-boucle). Dossier compteurs : NUIT_DIR (tests) sinon ~/.claude/nuit.
Attente de l'avis de l'utilisateur (phrase type ou question finale) sans AskUserQuestion dans le tour -> block
meme avec « FIN : » (meme plafond) ; ligne de recap « attend l'utilisateur » sans pop-up recent : une seule fois.
"""
import glob
import hashlib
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
REASON_POPUP = ("Tu attends l'avis de l'utilisateur sans pop-up : appelle AskUserQuestion maintenant (2-4 options, "
                "recommandation en premier), même avec une ligne « FIN : ». Si la question n'attend rien "
                "de lui, ou si AskUserQuestion n'est pas disponible ici, reformule sans question et continue.")
ATTENTE = re.compile(r"j'attends (ton|ta|tes|votre) (avis|oui|ok|accord|reponses?|retours?|validation|"
                     r"choix|decision|feu vert)|en attente de (ton|ta|tes|votre) |\bdis[- ]moi si\b")
QUEUE = 12          # lignes de fin de message examinees
TOURS_RECENTS = 3   # un pop-up de cet age couvre encore la ligne de recap
# marqueurs de travail restant, compares au texte passe par norm() ; "[ ]" couvre « - [ ] » et « * [ ] »
OUVERT = ("a faire", "prochain pas", "en cours", "[ ]", "⬜", "🔄", "❓")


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


def popup_recents(data):
    """(pop-up dans le tour courant, pop-up dans les TOURS_RECENTS derniers tours)."""
    path = data.get("transcript_path")
    if not path or not os.path.isfile(path):
        return False, False
    tour, dernier = 0, None
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    o = json.loads(line)
                except Exception:
                    continue
                if not isinstance(o, dict) or o.get("isSidechain"):
                    continue
                msg = o.get("message") if isinstance(o.get("message"), dict) else o
                c = msg.get("content")
                blocs = [b for b in c if isinstance(b, dict)] if isinstance(c, list) else []
                if o.get("type") == "user":
                    # vrai message : ni retour d'outil, ni injection (hook, tache de fond, resume)
                    if o.get("isMeta") or o.get("isCompactSummary"):
                        continue
                    if any(b.get("type") == "tool_result" for b in blocs):
                        continue
                    if isinstance(c, str) and c.lstrip().startswith("<task-notification"):
                        continue
                    tour += 1
                elif any(b.get("type") == "tool_use" and b.get("name") == "AskUserQuestion" for b in blocs):
                    dernier = tour
    except OSError:
        return False, False
    if dernier is None:
        return False, False
    return dernier == tour, tour - dernier < TOURS_RECENTS


def attente(rep):
    """(attente explicite de l'avis de l'utilisateur, lignes de recap « attend l'utilisateur »)."""
    txt = re.sub(r"```.*?```", " ", rep, flags=re.S)
    txt = re.sub(r"`[^`\n]*`|«[^»\n]*»|\"[^\"\n]*\"", " ", txt)  # citations : pas une attente
    lignes, recap = [], []
    for brute in txt.split("\n"):
        li = brute.strip()
        if not li or re.match(r"\W*(fin|nuit)\s*:", li):
            continue
        (recap if "❓" in li or "attend l'utilisateur" in li else lignes).append(li)
    if not lignes:
        return False, recap
    question = lignes[-1].rstrip(" *_~)]").endswith("?")
    return bool(question or ATTENTE.search("\n".join(lignes[-QUEUE:]))), recap


def deja_relance(data, recap):
    """Une seule relance par contenu de recap et par session (non remis a 0 par un message)."""
    p = cpt_path(data)[:-4] + ".recap"
    cle = hashlib.sha1("\n".join(recap).encode("utf-8")).hexdigest()
    try:
        with open(p, encoding="utf-8") as f:
            if cle in f.read().split():
                return True
    except OSError:
        pass
    os.makedirs(NUIT, exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(cle + "\n")
    return False


def prompt(data):
    rm(cpt_path(data))


def suivi_fini(data):
    """SUIVI.md du cwd lisible, au moins une case cochee et rien d'ouvert (ni dans lui, ni dans
    docs/SUIVI*.md ; marqueurs sans casse ni accents). Tout autre cas : False."""
    cwd = data.get("cwd")
    if not isinstance(cwd, str) or not cwd:
        return False
    try:
        with open(os.path.join(cwd, "SUIVI.md"), encoding="utf-8") as f:
            txt = norm(f.read())
        if "- [x]" not in txt or any(m in txt for m in OUVERT):
            return False
        for p in glob.glob(os.path.join(glob.escape(cwd), "docs", "SUIVI*.md")):
            with open(p, encoding="utf-8") as f:
                autre = norm(f.read())
            if any(m in autre for m in OUVERT):
                return False
    except (OSError, ValueError):
        return False
    return True


def stop(data):
    cp = cpt_path(data)
    rep = norm(derniere_reponse(data))
    raison = None
    dans_le_tour, recent = popup_recents(data)
    if not (dans_le_tour or popup_en_attente(data)):
        explicite, recap = attente(rep)
        if explicite or (recap and not recent and not deja_relance(data, recap)):
            raison = REASON_POPUP  # prime sur « FIN : »
    if raison is None:
        if re.search(r"(^|\n)\s*\W*(fin|nuit)\s*:", rep) or popup_en_attente(data) or suivi_fini(data):
            rm(cp)
            return
        raison = REASON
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
    sys.stdout.write(json.dumps({"decision": "block", "reason": raison}))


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
