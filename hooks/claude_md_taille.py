# Hook UserPromptSubmit : si le CLAUDE.md du projet depasse la limite, le signaler a Claude
# (sans tokens tant qu'il est sous la limite). Le menage suit le skill « menage-claude-md ».
import json
import os
import sys

LIMITE = 15_000  # octets (~150 lignes de 100 caracteres)

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)

# CLAUDE.md global : relu par toutes les conversations. Le menage se fait dans PIPELINE seulement.
LIMITE_GLOBALE = 18_000
DEPOT_PIPELINE = "pipeline"  # nom du dossier du dépôt pipeline : à adapter
cwd = data.get("cwd") or os.getcwd()
glob = os.path.join(os.path.expanduser("~"), ".claude", "CLAUDE.md")
if DEPOT_PIPELINE in cwd and os.path.isfile(glob) and os.path.getsize(glob) > LIMITE_GLOBALE:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": (
        f"CLAUDE.md global trop gros : {os.path.getsize(glob) // 1000} Ko (limite {LIMITE_GLOBALE // 1000} Ko). "
        "A alleger ici (PIPELINE) en fin de tache, avec copie d'avant et ligne au registre.")}}))
    sys.exit(0)
for nom in ("CLAUDE.md", os.path.join(".claude", "CLAUDE.md")):
    chemin = os.path.join(cwd, nom)
    if os.path.isfile(chemin):
        taille = os.path.getsize(chemin)
        if taille > LIMITE:
            msg = (f"CLAUDE.md du projet trop gros : {taille // 1000} Ko (limite {LIMITE // 1000} Ko), "
                   f"{chemin}. A la fin de la tache en cours (pas pendant un workflow ou un agent qui "
                   "ecrit dedans), lancer le skill menage-claude-md.")
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit", "additionalContext": msg}}))
        break
sys.exit(0)
