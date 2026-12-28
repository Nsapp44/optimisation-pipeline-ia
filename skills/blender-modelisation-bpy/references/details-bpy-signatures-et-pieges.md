# details_bpy.py : retours, arguments, limites et façade type

Quand la lire : avant d'appeler `details_bpy` (passe 1 de la recette `asset-use-de-zero.md`), pour connaître les valeurs de retour et les pièges. Le script n'est jamais modifié.

## Import
`sys.dont_write_bytecode = True` AVANT l'import (sinon un `__pycache__` apparaît dans `scripts/` du skill), puis `sys.path.insert(0, r"~/.claude/skills/blender-modelisation-bpy/scripts")` et `import details_bpy as db`.

## Repère
Plan de pose = XY local, +Z local = normale sortante. `repere(origine, normale, haut)` donne la matrice local -> monde. Le maillage reste local : les coordonnées Objet d'une matière suivent le détail. Exceptions en coordonnées monde : `rivets_points`, `faces_cachees`.

## Retours
- `hublot` -> (anneau, verre) ; `joint_hublot` -> objet ; `face_anneau` -> (rayon, z).
- `charniere` -> (plaque, [pions], goujons) ; `tiroir` -> (façade, gorge, fente, lèvre) ; `plaque_rivetee` -> (plaque, rivets).
- `tambour` -> un objet ; matière 0 = cuve, 1 = ailettes et moyeu.
- `rivets_cercle` -> objet ou None ; `obj["n_rivets"]` = nombre posé.
- `faces_cachees` -> liste d'objets ; défaut `flanc="+X"`, argument `nom` ; refuse une direction parallèle à la façade ou verticale.

## Arguments
- `panneau_dense` : `trou` = (cu, cv, r) ou ((cu, cv), r) depuis le coin bas-gauche du panneau.
- `rivets_cercle` : `exclure` = fonction (u, v) -> bool ou liste de boîtes (u0, u1, v0, v1).
- Un détail posé sur une tôle déplacée s'enfonce de 2 mm (`enfonce`) ; `plaque_rivetee` : `ep` = saillie visible.

## Limites
- Vitre et tambour = surfaces ouvertes (transmission sans volume fermé).
- Mises à l'échelle (autres rayons, autre profondeur) non testées.
- La gorge du tiroir ne fait que ~2 px à 960 px de large : la juger en gros plan.
- Contrôle à sec avant rendu : prévoir un mode `--sec` dans son script d'essai (construction sans rendu, moins de 30 s) : `blender -b --factory-startup -P <script>.py -- --sec`.

## Façade type (exemple, pas une règle)
3 tôles séparées par des joints ouverts de 3 mm, caisson sombre derrière, plinthe en retrait, trou couvert par l'anneau et la lèvre du tambour, UV 0..1 par panneau.
