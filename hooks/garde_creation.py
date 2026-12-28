"""Hook PreToolUse : la conversation ne dessine pas elle-même.

Refuse au fil principal l'écriture d'une page ou d'un SVG de plus de 30 lignes dans un dossier de maquette, de pistes ou de logo.
Laisse passer : les retouches courtes, les sous-agents (executant-ui, doc-haut-de-gamme...), le code hors de ces dossiers.
Un Claude seul (seul.py) a son propre dossier de réglages : il ne voit jamais ce hook. Toute erreur = laisser passer.
"""
import json
import re
import sys

FICHIER = re.compile(r"\.(html?|svg|css|jsx?|tsx|astro|vue)$", re.I)
DOSSIER = re.compile(r"maquette|mockup|pistes?\b|temoins?\b|propositions?\b|propals?\b|logos?\b|prototype|animation", re.I)
VERS = re.compile(r"(?:>>?|\btee\b(?:\s+-a)?|Out-File|Set-Content)\s*(?:-\w+\s+)*[\"']?([^\s\"'|;&<>]+\.(?:html?|svg|css|jsx?|tsx|astro|vue))", re.I)
MAXI, CAR = 30, 3000
RAISON = ("Refusé (accord de l'utilisateur, 25/12/2026) : cette conversation ne dessine pas elle-même une maquette, une page ou un SVG. "
          "Document : agent `doc-haut-de-gamme`. Application ou site : agent `architecte` (model opus) conçoit, `executant-ui` code. "
          "Page animée, vidéo, 3D, marque, logo : demande courte (modèle <depot-pipeline>/docs/demande_type_opus_seul.md), puis en fond "
          "`<python.exe> -B <depot-pipeline>/outils/seul.py --modele opus --dossier <dossier> --demande <demande.md>` ; "
          "ses retours : même commande avec `--reprendre <session>`. Une retouche de moins de 30 lignes reste permise. "
          "Ne pas contourner par une autre commande ; si la voie prévue ne marche pas, le dire à l'utilisateur.")


def gros(t):
    return t.count("\n") + 1 > MAXI or len(t) > CAR


def main():
    d = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
    if d.get("agent_id"):
        return
    e, o = d.get("tool_input") or {}, d.get("tool_name")
    if o in ("Write", "Edit"):
        cibles, texte = [str(e.get("file_path", ""))], str(e.get("content") or e.get("new_string") or "")
    elif o in ("Bash", "PowerShell"):
        texte = str(e.get("command", ""))
        cibles = VERS.findall(texte)
    else:
        return
    if gros(texte) and any(FICHIER.search(c) and DOSSIER.search(c) for c in cibles):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                  "permissionDecisionReason": RAISON}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
