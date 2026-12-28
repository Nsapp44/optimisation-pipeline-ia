---
name: blender-baking
description: "Savoir QUAND cuire (bake) dans Blender et avec quels réglages Cycles : lightmap ou AO pour le web / temps réel (glTF + 2e UV), figer des cartes procédurales en images, normales haute -> basse définition. À appeler avant tout bake, ou quand on se demande si cuire sert. Par défaut, pour un rendu Cycles hors temps réel, NE PAS cuire la lumière (déjà calculée à chaque image). Pas pour régler la lumière (blender-lumiere-fidelite) ni les matières (blender-textures-relief). Beaucoup de réglages sont [NV] : non testés en headless chez nous."
---

# Cuisson (baking) Blender

Chapeau : `blender-methode-fidelite`. Modélisation/cuisson = Opus seul (`<depot-pipeline>/outils/seul.py`) ; les agents Sonnet de rendu/vidéo ne cuisent pas.

## Règles dures
- Rendu Cycles hors temps réel : pas de lightmap, la lumière globale est déjà recalculée à chaque image. Ne cuire que pour : web / temps réel (glTF + 2e UV), précalculer une AO, figer des cartes procédurales en images, normales haute -> basse définition.
- Une cuisson de lumière est à REFAIRE à chaque changement de lumière ou de géométrie ; ne jamais cuire avant que les portes 1 et 2 soient mesurées.
- Cuire n'est pas un moyen de compenser une lumière fade (interdit de compenser) : on corrige la source.
- Tout réglage de ce skill est [NV] tant qu'il n'a pas tourné en headless 5.0.1 ; l'écrire « essayé » tant que la sortie n'a pas été regardée (carte + objet cuit).
- Un bake demande : UV dépliée sans chevauchement, une image cible par objet (nœud Image Texture ACTIF dans la matière), marge 16 px.
- Aucune installation d'addon de bake sans accord de l'utilisateur.

## Table : si la tâche touche X, lis d'abord
| Tâche | Fichier |
|---|---|
| Quand cuire, quoi cuire, réglages Cycles de bake, enchaînement headless | `~/.claude/skills/blender-baking/references/reglages-bake.md` |
| Lumière à régler avant de cuire | `~/.claude/skills/blender-lumiere-fidelite/SKILL.md` |
| UV, matières, échelle en mètres | `~/.claude/skills/blender-textures-relief/SKILL.md` |
| Section « Light map / bake » de la recherche | `~/.claude/skills/blender-methode-fidelite/references/lumiere.md` |
