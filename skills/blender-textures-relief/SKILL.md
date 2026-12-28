---
name: blender-textures-relief
description: "Porte 3 de la refonte d'une image en 3D Blender : MATIÈRES, textures, faux relief, saleté et UV. Décider « modéliser ou faux relief ? », câbler normal / bump / displacement, roughness jamais uniforme, images de données en Non-Color, UV en mètres, contrôle automatique des matières et matériaux en couches (materiaux_couches.py). À appeler dès qu'on texture, salit, donne du relief ou corrige des matières trop propres ou plates dans une scène Blender bpy ; pas pour la lumière (blender-lumiere-fidelite) ni la cuisson (blender-baking)."
---

# Textures, matières et faux relief (porte 3)

S'ouvre quand la géométrie (porte 1) et la lumière (porte 2) sont mesurées. Chapeau : `blender-methode-fidelite`. Matières = Opus seul (`<depot-pipeline>/outils/seul.py`) ; les agents Sonnet de rendu/vidéo ne texturent pas.

## Asset usé refait seul (22/11/2026)
Modules prêts : `scripts/cartes_usure.py` (cartes d'albédo/rugosité/hauteur/masque tirées de la référence, Python pur, hors Blender) et `scripts/matieres_usure.py` (bpy : `mat_cartes`, `mat_metal_use`, `mat_verre_sale`, `mat_tambour_perfore`, `mat_caoutchouc`, `mat_rivet`...), dans `~/.claude/skills/blender-textures-relief/scripts/` (`sys.dont_write_bytecode = True` puis `sys.path.insert`). **Les cartes tirées de la référence font le résultat** (couper le vrai déplacement 4 mm = 0,7/255 d'écart) : Bump suffit, tout procédural sans carte interdit pour une tôle rouillée. Recette, ordre des appels, critère d'arrêt : `~/.claude/skills/blender-methode-fidelite/references/asset-use-de-zero.md` (lire d'abord). Travail seul : variante solo de la règle « pas de matière à l'aveugle » (couleurs mesurées sur la photo), voir `solo-defauts-et-limites.md` dans le même dossier.

## Règles dures
- **RÈGLE DURE (13/12) : toute matière RÉELLE (métal, bois, cuir, tissu, pierre, béton…) = d'abord une texture PBR CC0 existante (Poly Haven, ambientCG), téléchargée d'office (téléchargement libre, licence citée, dossier neuf, rien d'exécuté). HDRI pour les reflets sauf si le skill lumière dit autrement. Shader fait main = dernier recours après recherche. Dire en tête de rapport : « textures prises : <nom, licence> » ou « pas de texture trouvée pour X, après N recherches ».**
- **RÈGLE DURE (15/11/2026) : scène fidèle = ~40 % lumière, ~40 % matériaux, ~10 % placement, ~10 % modélisation ; JAMAIS de matière à l'aveugle (curseurs, fiches).** Avant tout matériau : lire le concept, chercher de vraies références (CC0, téléchargement libre, licence citée), planche GPT, UN masque pilote couleur+rugosité+relief, triptyque concept | réel | rendu montré à l'utilisateur, relief prouvé en lumière rasante ; 2 passes sans gain = améliorer le skill et repartir de zéro (max 5). Procédure : `~/.claude/skills/blender-textures-relief/references/matiere-fidele.md`.
- **Modéliser ou faux relief ?** Relief qui change la silhouette ou vu de profil/de près : MODÉLISER. Fin vu de face (joints, grain, rivets, lettrage en creux) : normal/bump. Gros relief sur grande surface visible : displacement. Détail long à modéliser vu de loin : texture faussement 3D (DeepBump, à installer). Parallaxe : inutile en Cycles [NV].
- Roughness JAMAIS uniforme (cause n°1 du rendu fade) : bruit faible contraste (environ plus ou moins 25 %) + carte de saleté.
- Images de données (Roughness, Normal, Height, Metallic) en `Non-Color` ; seule la couleur en sRGB.
- Normal : image -> `ShaderNodeNormalMap` -> Normal du Principled, jamais l'image en direct ; normale OpenGL attendue (sinon inverser le vert).
- UV / échelle en mètres réels (Mapping Scale = 1 / taille réelle) ; répétition visible : projection Box + coordonnées Object [NV pour `projection_blend`].
- La saleté va où elle se forme (coins, bas des murs, creux, coulures vers le bas) ; crasse = creux + (1 - AO). Pas de carte AO multipliée sur la couleur en Cycles.
- Porte 3 : crop natif du concept à côté du crop du rendu, mêmes couleurs mesurées à points fixes. « Fait » = mesure + paire de crops.
- Valeur de matière (rugosité, coat...) : pas à l'aveugle. Pavé de dosage (3 variantes, studio + scène, billes étalons, mesures, crop GPT), pop-up l'utilisateur avec la planche, puis UN rendu complet. Métal : metallic 0 ou 1, jamais entre.
- **Audit m43-m46 (21/11/2026)** : mesurer séparément métal propre / terni / rouille ; deux matières ne lisent jamais la même carte (corrélation < 0,3) ; révolution ou lèvres = bruit 3D Objet ou UV, jamais projection plane. Détail : `references/regles-matiere-audit.md`.
- **Porte placement (24/11/2026) : avant toute passe de texture, rendu damier UV (même caméra, crops natifs de toutes les zones dont bord droit et parois cachées) ; cases régulières exigées.** EXTEND interdit en UV hors bord traité ; paroi courbe/perpendiculaire = sa propre bande UV ou projection cylindrique. Détail et script `scripts/damier_uv.py` : `~/.claude/skills/blender-textures-relief/references/placement-textures.md`.
- Contrôle des matières AVANT et APRÈS chaque passe de porte 3. Rien d'installé sans accord ; NodeToPython (matière faite en interface -> script rejouable) et DeepBump (photo -> normal) sont des outils possibles (noter leur commande dans le SUIVI du chantier).

## Contrôle des matières
Script de contrôle non fourni dans ce dépôt ; ce qu'il vérifie : `references/controle-matieres.md`.

## Si la tâche touche X, lis d'abord
| Tâche | Fichier |
|---|---|
| Liste complète (cartes, displacement, Bevel, usure, sources de textures, changements 5.0) | `~/.claude/skills/blender-methode-fidelite/references/matieres.md` |
| Contrôle des matières, matériaux en couches, outils (NodeToPython, DeepBump, Poly Haven, ambientCG) | `~/.claude/skills/blender-textures-relief/references/controle-matieres.md` |
| Cuire une carte (AO, normales haute -> basse) | skill `blender-baking` |
| Choisir une valeur de matière : pavé de dosage, planche, pop-up l'utilisateur | `~/.claude/skills/blender-textures-relief/references/pave-dosage.md` |
| Recette métal / émail / rouille (brouillon non prouvé) | `~/.claude/skills/blender-textures-relief/references/recette-matiere-brouillon.md` |
| Textures qui s'étirent / s'estompent, damier UV, EXTEND/REPEAT, mapping par pièce | `~/.claude/skills/blender-textures-relief/references/placement-textures.md` |
| Règles audit m43-m46 : métal propre/terni/rouille, cartes distinctes, pièces de révolution | `~/.claude/skills/blender-textures-relief/references/regles-matiere-audit.md` |
