# Contrôle des matières, matériaux en couches, outils

Quand la lire : avant ou après une passe de porte 3, ou en choisissant un outil de texture. [V] = utilisé chez nous. [NV] = non vérifié en headless 5.0.1.

## Contrôle par matière (lecture seule)
- Script non fourni dans ce dépôt.
- À vérifier par matière : roughness non constante, Normal Map ou Bump présent, images de données en Non-Color, aucune texture manquante. Verdicts OK / AVERT / ECHEC / exempt. [V]
- Limite : des groupes de nœuds non descendus donnent des faux positifs (regarder le graphe). [V]

## Matériaux en couches
- Matériaux en couches (textures CC0 + masques procéduraux), appliqués APRÈS le chargement des assets et le placement/échelle final(e) des racines (UV cuit avec `matrix_world`). [V]
- Matériaux partagés, application idempotente. [V]
- Couche UV `UV_m` (projection cubique, en mètres) ajoutée en mémoire ; Mapping en vraie échelle (scale = 1 / période en m). Prérequis Cycles (nœuds Bevel/AO). [V]
- Avant d'écrire un nouveau script de matière : `ls` du dossier, lire l'existant.

## Outils (décision l'utilisateur 14/11/2026)
| Outil | Licence | État | Usage |
|---|---|---|---|
| API Poly Haven + ambientCG (script `requests`, User-Agent générique) | assets CC0 | utilisé | textures et modèles ; type Decal d'ambientCG [NV] |
| NodeToPython 4.2.0 | GPL-3.0 | extension, export headless [NV] | matière faite une fois en interface -> script bpy rejouable |
| DeepBump (CLI `cli.py`, onnxruntime) | GPL-3.0 | testé | photo / texture peinte -> normal / height |
| Bevel + AO + Noise/Voronoi natifs | Blender | utilisé | bords usés, crasse des creux, coulures |
| sketch3d-blender-materials (MIT), procedural-material-pack (CC0) | - | à lire pour s'inspirer | flaques, verre dépoli |
| Slap It! ; ninofiliu addon (GPL) ; Node Wrangler (échoue en headless) | - | NE PAS copier / utiliser | - |
Rien de prêt trouvé pour verre sale et coulures : à faire en nœuds.
