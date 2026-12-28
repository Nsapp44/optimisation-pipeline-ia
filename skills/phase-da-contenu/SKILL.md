---
name: phase-da-contenu
description: "PHASE DA (direction artistique) obligatoire avant de produire un contenu réseaux NOUVEAU de l'utilisateur (TikTok, Shorts, LinkedIn, Instagram Reels, Pinterest, Google, histoires) : nouvelle série, nouvelle direction artistique, idée neuve. À appeler dès qu'on parle de « nouvelle série », « nouvelle idée de vidéo », « nouveau style », « propose-moi une DA », « storyboard/maquette d'un contenu » ; produit pistes maquettées, planches, choix par pop-up, un plan animé test. PAS pour les formats préfaits ni pour les épisodes suivants d'une série déjà validée."
---

# Phase DA : contenu réseaux NOUVEAU (créé le 25/11/2026)

Demande de l'utilisateur : sur du neuf, on fait d'abord maquette + storyboard, on lui demande la DA, on le guide et on propose. Une fois validé et « toutes les pièces en main », on produit les épisodes. Liberté totale, se donner à fond, viser haut ; seule contrainte = la petite DA du compte.

## Quand
- OUI : nouvelle série, nouvelle direction artistique, idée neuve.
- NON : formats préfaits, épisodes suivants d'une série dont la DA est déjà validée. Ils vont direct en production.

## Qui (modèle)
- Phase DA = **Opus, JAMAIS Fable** : toujours un Opus seul lancé par le fil principal, même si la conversation est sur Opus (`<depot-pipeline>/outils/seul.py --modele opus`, demande d'après `<depot-pipeline>/docs/demande_type_opus_seul.md` ; il ne charge aucun skill : mettre dans la demande la charte du compte et les réponses de l'entretien). Sonnet ne conçoit pas la DA.
- Recherche de références = `chercheur-web` (le fil principal ne cherche pas lui-même). Production ensuite = fil principal en Sonnet avec les skills vidéo (`executant-ui` pour une page), sans repasser par la phase DA.

## Déroulé (détail et pièges : `~/.claude/skills/phase-da-contenu/references/methode.md`)
1. Entretien d'abord (skill `ideation`), puis son intention en 1 ligne + rappeler la charte du compte (résolution, durée max, palette ; case « à vérifier » = `chercheur-web` d'abord), pas de secousse, de flash ni de zoom gratuit.
2. `chercheur-web` : recherche courte et ciblée de références pro (motion design, vidéos qui donnent envie), le préciser dans la consigne -> tableau « trouvé / ce qu'on reprend ».
3. 2-3 pistes vraiment différentes, chacune maquettée en HTML/CSS statique (3-4 plans clés, vraies photos/sources), stills + 1 planche par piste ; relecture critique de chaque planche AVANT de la montrer (lisibilité, aucun nom sous un visage non attesté, rien de tronqué).
4. Envoyer les planches (SendUserFile) + pop-up `AskUserQuestion`, recommandation en premier.
5. Après le choix : UN plan animé de 3-5 s pour valider le mouvement.
6. Validé = pièces en main -> production des épisodes, sans refaire la phase DA.

## Règles dures
- Pas de production d'épisode tant que la DA n'est pas validée par l'utilisateur (pop-up).
- Ne pas modéliser en Blender ici (Opus seul, lancé par le fil principal : `<depot-pipeline>/outils/seul.py`) ; ne rien publier.
- Ambition : propositions audacieuses, pas trois variantes d'une même idée ; pistes réellement différentes.

## Quelle doc lire
| Tâche touche | Lire |
|---|---|
| Déroulé détaillé, relecture critique de planche, format du rapport | `~/.claude/skills/phase-da-contenu/references/methode.md` |
