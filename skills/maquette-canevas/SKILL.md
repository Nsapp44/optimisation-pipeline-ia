---
name: maquette-canevas
description: "Faire, vérifier ou publier une maquette d'ÉCRANS cliquable (canevas claude.ai) avant de coder une appli ou un écran ; pas une maquette 3D physique ; à utiliser pour « fais la maquette », « points maquette »."
---

# Maquette d'écrans sur un canevas claude.ai

But : valider **avant le code** des écrans cliquables que l'utilisateur parcourt sur un canevas privé. Une référence (« comme telle appli ») ne remplace pas la maquette. Textes : `ux-copy` ; relecture : `design-critique`, `accessibility-review` ; écrans Qt : `qt-ui-design`. Captures et tests dans un **agent** (plus de 2-3 captures).

## Qui fait la maquette
- **Première maquette ou changement majeur = Opus medium**. Jamais dessinée par le fil principal, même sur Opus : application ou site = `architecte` (`model: "opus"`) ; page animée ou marque = Opus seul (`<depot-pipeline>/outils/seul.py`).
- **Changement léger sur maquette validée = Sonnet, puis `architecte` relit les captures.**
- Rapport : captures avant/après côte à côte, liste des changements (une ligne chacun), verdict d'`architecte` (2-3 lignes), écarts restants. Sans cela, pas « fait ».
- Pas de code d'interface tant que l'utilisateur n'a pas validé la maquette, puis son kit, et répondu aux questions.

## Trois pages vivantes grossières (23/12)
- Idée pas trouvée : skill `ideation` d'abord.
- **Trois pages vivantes grossières côte à côte**, vraiment différentes, faites par un seul Opus, animations comprises.
- Les montrer dès que « ça marche » : regardées sur ordinateur et téléphone, rien de cassé ; le reste peut être grossier. L'utilisateur est sur téléphone : une courte vidéo de chacune.
- Reprendre de l'existant (mouvements, boutons, mises en page) : licence vérifiée ; licence limitée = idée seulement, pas de copie.
- **Après validation** : en tirer le kit et les règles communes du site (skill `identite-marque`), que l'utilisateur valide toujours avant le code, même pour une seule page. Ensuite le code s'enchaîne seul : les animations de la maquette sont reprises telles quelles, Sonnet code proprement le reste, et le créateur compare la page finie à la maquette avant de la montrer.

## Quelle doc lire (à la demande)
Dossier : `~/.claude/skills/maquette-canevas/references/`
| La tâche touche | Lire |
|---|---|
| Créer ou modifier les planches : générateur, socle, format `.dc.html` | `construire.md` |
| Contrôler une planche, publier ou mettre à jour le canevas | `verifier-publier.md` |
| Montrer une version, traiter les retours, ranger après validation | `presenter.md` |
