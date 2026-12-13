"""Journal des messages de l'utilisateur (zero token). UserPromptSubmit : ajoute le message ; SessionStart(compact) : relit les 40 dernieres lignes."""
import sys, json, os, datetime
D = os.path.expanduser("~/.claude/journal"); os.makedirs(D, exist_ok=True)
try:
    j = json.load(sys.stdin)
except Exception:
    sys.exit(0)
f = os.path.join(D, str(j.get("session_id", "x")) + ".md")
if j.get("hook_event_name") == "UserPromptSubmit":
    p = (j.get("prompt") or "").replace("\r", "").strip()
    if p:
        with open(f, "a", encoding="utf-8") as o:
            o.write("[%s] %s\n" % (datetime.datetime.now().strftime("%d/%m %H:%M"), p[:1500].replace("\n", " / ")))
        if len(p) > 500:
            print("CHECK-COMPRIS : message long de l'utilisateur. Si 3 demandes ou plus : tout dans la File du SUIVI, 1re ligne « j'ai compris : 1… 2… 3… », UN pop-up de questions sur les points flous, lancer les points clairs. Voir ~/.claude/docs/conversations_file_demandes.md.")
elif os.path.exists(f):
    l = open(f, encoding="utf-8").read().splitlines()[-40:]
    print("Journal des derniers messages de l'utilisateur (verbatim, a rapprocher de la File du SUIVI.md) :\n" + "\n".join(l) + "\nCONTROLE : relire SUIVI.md ; toute demande ci-dessus absente de la File des demandes doit y etre ajoutee AVANT de repondre. Passation refusee (Remote Control) : ecrire SUIVI.md propre, puis dire a l'utilisateur de passer sur l'ordi 10 s ou de faire /clear et relire SUIVI.md.")
