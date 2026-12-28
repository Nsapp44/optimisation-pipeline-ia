---
name: blender-modelisation-bpy
description: "Porte 1 de la refonte d'une image en 3D Blender (bpy headless) : caler la caméra, construire la white box puis les vrais volumes, mesurer l'IoU par élément (cible >= 0,85), faire des surcharges mNN(), éviter les pièges bpy en headless 5.0. À appeler pour modéliser, placer, recaler ou mesurer la GÉOMÉTRIE d'une scène d'après un concept ; pas pour la lumière (blender-lumiere-fidelite) ni les matières (blender-textures-relief). Modélisation = Opus seul (<depot-pipeline>/outils/seul.py), architecte en repli ; les agents Sonnet ne modélisent pas."
---

# Modélisation Blender bpy : géométrie et caméra (porte 1)

Chapeau et règles communes : skill `blender-methode-fidelite` (le lire d'abord). Ici : seulement la géométrie. Modélisation = Opus seul (`<depot-pipeline>/outils/seul.py`), `architecte` en repli ; `testeur` lance les mesures ; un agent Sonnet ne modélise jamais.

## Petits détails dès la passe 1 (22/11/2026)
Module prêt : `~/.claude/skills/blender-modelisation-bpy/scripts/details_bpy.py` (bpy : `panneau_dense`, `faces_cachees`, `hublot`, `joint_hublot`, `rivets_cercle`, `tambour` à ailettes, `charniere`, `tiroir`, `plaque_rivetee`, briques `boite`/`tour`/`cyl`/`anneau`/`biseau`...). Import : `sys.dont_write_bytecode = True` puis `sys.path.insert(0, <dossier scripts>)`. Asset usé refait seul : poser TOUS ces détails et toutes les faces cachées (dessus, dos, flancs, socle) dès la passe 1, jamais « plus tard ». Recette complète, critère d'arrêt : `~/.claude/skills/blender-methode-fidelite/references/asset-use-de-zero.md` (lire d'abord).

## Règles dures
- Caméra calée EN PREMIER (focale, position, visée) sur 3-4 repères du concept ; tout objet placé avant est à revérifier.
- Tableau de référence (décalage x/y, rapport de taille, IoU par élément) AVANT toute correction. Pas de tableau = aucun progrès prouvable.
- Une passe = les 3 pires éléments, géométrie seulement ; ni lumière ni matières.
- Cible IoU par élément >= 0,85, mesurée sur la scène construite avec ses surcharges, partie VISIBLE de l'objet, à l'image clé de chaque plan.
- Un bon IoU ne suffit pas : regarder le crop (objet caché derrière un autre).
- Surcharges dans une fonction `mNN()` ; sauvegarde `*_avant_mNN.py` ; une passe qui dégrade un élément bon est annulée.
- Un objet déplacé pour un seul plan : clés d'image limitées à ce plan. Les lumières liées à l'objet sont listées « à déplacer en porte 2 ».
- 2 passes sans progrès sur un élément : changer de levier (asset CC0 importé, remodélisation), jamais une 3e passe identique.
- Ne pas modifier les fichiers gelés du projet ; surcharger dans le script d'assemblage.
- Chanfrein/bevel TOUJOURS sur les arêtes (aide les reflets) : `references/chanfrein-bevel.md` ; lumières d'après concept : skill `blender-analyse-lumieres`.
- Ordre de construction : blockout aux bonnes proportions, puis biseau + normales pondérées sur les volumes durs, puis gros / moyen / petit détail ; asset CC0 (Poly Haven) avant bmesh. [NV : ordre non testé chez nous, repris de PLAN_METHODE_3D.md]

## Si la tâche touche X, lis d'abord
| Tâche | Fichier |
|---|---|
| Porte 0/1 : références, white box, tableau, pièges de mesure, conduite des rendus | `~/.claude/skills/blender-methode-fidelite/references/geometrie.md` |
| Pièges bpy headless 5.0, commandes de mesure | `~/.claude/skills/blender-modelisation-bpy/references/pieges-bpy-headless.md` |
| Quoi modéliser (trajet caméra) ou laisser en couches plates, émetteurs, reflets | `~/.claude/skills/blender-methode-fidelite/references/scenario-et-reflets.md` |
| Retours, arguments, limites et façade type de `details_bpy.py` | `~/.claude/skills/blender-modelisation-bpy/references/details-bpy-signatures-et-pieges.md` |
| Cotes réelles, planches, plan de dessus | skill `blender-planches-reference` |
| Lumière / matières | `blender-lumiere-fidelite` / `blender-textures-relief` |
| Un asset isolé (fiche, vrais exemples, studio, scène à la fin) | `blender-methode-fidelite/references/pipeline-asset-isole.md` |
| Leçons d'objets de rayon (réalisme, sachet, délavé, lots GPT) | `~/.claude/skills/blender-modelisation-bpy/references/lecons-realisme-objets.md` |

## Preuve de « fait »
Tableau avant -> après par élément + paire de crops natifs (boîtes concept en vert, scène en rouge, regardées une fois pour valider le tableau).
