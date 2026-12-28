#!/usr/bin/env python
# Hook UserPromptSubmit : sur un message de l'utilisateur qui touche visuel/maquette/rendu
# ou document haut de gamme (présentation, plaquette, catalogue...),
# rappelle la méthode de création, Opus/architecte et "chercher l'existant avant de redessiner" ;
# pour un document, cite en plus l'agent doc-haut-de-gamme.
# Rappel seulement, jamais bloquant. Ne plante jamais : toute erreur -> sortie vide, code 0.
import json
import re
import sys
import unicodedata

RAPPEL = (
    "RAPPEL VISUEL (hook, méthode de l'utilisateur 23/12) : sujet maquette/visuel/rendu/vidéo/3D. "
    "1) Cette conversation ne dessine JAMAIS elle-même, ni sur Sonnet ni sur Opus. Suivre la recette du préféré selon le type "
    "(<depot-pipeline>/docs/recettes_validees.md). "
    "DOCUMENT (catalogue, plaquette, présentation, PDF) : agent `doc-haut-de-gamme`. "
    "APPLICATION ou SITE : agent `architecte` (model opus) conçoit la maquette, `executant-ui` code, `architecte` contrôle les captures. "
    "PAGE ANIMÉE, VIDÉO, 3D, MARQUE, LOGO : un Opus SEUL, demande courte (modèle <depot-pipeline>/docs/demande_type_opus_seul.md), puis en fond "
    "`<python.exe> -B <depot-pipeline>/outils/seul.py --modele opus --dossier <dossier> --demande <demande.md>` ; "
    "retour de l'utilisateur = même commande avec `--reprendre <session>`. Refus ou panne : le dire, ne pas dessiner à la place. "
    "2) Idée floue : le faire parler d'abord ; petits visuels d'appui permis dans les questions, ni piste ni rendu avant le besoin ecrit. "
    "3) Idée nouvelle : trois pistes bien différentes (proche, plus loin, osée). "
    "4) Avant de montrer : déjà vu ? crédible en vrai ? "
    "5) Avant de redessiner : chercher un rendu/modèle existant (Blender, .bak, git log) et le dire. "
    "6) 3e rejet : passage Opus obligatoire, la session le DIT."
)
RAPPEL_DOC = (
    " 7) DOCUMENT (règle l'utilisateur 16/12) : s'il s'agit d'une présentation/PPTX, d'un deck, d'une plaquette, "
    "d'un catalogue ou d'un document client, passer par l'agent `doc-haut-de-gamme`, une phase par appel "
    "(propals, puis da-et-temoins, puis lots) ; aucun lot avant l'OK de l'utilisateur sur les pages témoins ; "
    "ne pas écrire soi-même un générateur pptxgenjs/python-pptx de slides de plus de ~30 lignes."
)
# Les motifs s'écrivent SANS accent : ils sont cherchés dans norm(prompt).
RX_DOC = re.compile(r"\b(?:presentation|slide|pptx|powerpoint|deck|plaquette|catalogue|fade|claque|documents? clients?)")
RX = re.compile(r"\b(?:maquette|visuel|rendu|accroche|logo|design|carrousel|animation|illustration|refais|redessine|pas beau|moche|videos?\b|3d\b|blender|modelis|svg\b|sites?\b|appli(?:s|cations?)?\b|pages? animees?\b|image de marque|identite)")


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def main():
    data = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
    p = data.get("prompt", "")
    if not isinstance(p, str) or not p.strip() or p.lstrip().startswith("<"):
        return
    n = norm(p)
    doc = RX_DOC.search(n)
    if doc or RX.search(n):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                  "additionalContext": RAPPEL + (RAPPEL_DOC if doc else "")}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
