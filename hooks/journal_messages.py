"""Journal des messages de l'utilisateur (zero token). UserPromptSubmit : ajoute le message ; SessionStart(compact) : relit les 40 dernieres lignes."""
import sys, json, os, datetime
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
D = os.path.expanduser("~/.claude/journal"); os.makedirs(D, exist_ok=True)
try:
    j = json.loads(sys.stdin.buffer.read().decode("utf-8"))
except Exception:
    sys.exit(0)
def est_auto(p):
    # rapport d'agent, fin de tache de fond, evenement de l'app : jamais un message de l'utilisateur
    return p.startswith(("<task-notification", "[SYSTEM NOTIFICATION", "<side-sessions-event", "<ci-monitor-event")) or "[Subagent hand-back]" in p[:300]
f = os.path.join(D, str(j.get("session_id", "x")) + ".md")
if j.get("hook_event_name") == "UserPromptSubmit":
    p = (j.get("prompt") or "").replace("\r", "").strip()
    if p:
        tag = "[auto] " if est_auto(p) else "[session] " if p.startswith(("<cross-session-message", "Another Claude session", "Background (from the session", "<agent-message")) else ""
        with open(f, "a", encoding="utf-8") as o:
            o.write("[%s] %s%s\n" % (datetime.datetime.now().strftime("%d/%m %H:%M"), tag, p.replace("\n", " / ")))
        if len(p) > 500 and not tag:
            print("CHECK-COMPRIS : message long de l'utilisateur. Si 3 demandes ou plus : tout dans la File du SUIVI, 1re ligne « j'ai compris : 1… 2… 3… » (UNE ligne de file ET une ligne du bloc « Où on en est » par demande distincte, jamais un item qui les regroupe), UN pop-up de questions sur les points flous, lancer les points clairs. Voir ~/.claude/docs/conversations_file_demandes.md.")
elif os.path.exists(f):
    L = open(f, encoding="utf-8").read().splitlines()
    out, n = [], 0
    L = [x for x in L if not x[14:].startswith("[auto]") and not est_auto(x[14:])]
    for i, x in enumerate(reversed(L[-40:])):
        m = 400 if i < 2 else 150  # les 2 derniers plus longs
        c = x if len(x) <= m + 20 else x[:m] + "... (%d car., texte complet dans le journal)" % len(x)
        if n + len(c) > 1500:
            break
        out.append(c); n += len(c) + 1
    out.reverse()
    print("Journal (les plus recents en bas ; messages coupes ici, texte COMPLET dans " + f.replace("\\", "/") + " : le lire avant de repondre) :\n" + "\n".join(out) + "\nCONTROLE : relire SUIVI.md ; toute demande du journal absente de la File doit y etre ajoutee AVANT de repondre (une ligne par demande distincte). [session] = message d'une autre session, pas de l'utilisateur. Passation refusee (Remote Control) : ecrire SUIVI.md propre.")
