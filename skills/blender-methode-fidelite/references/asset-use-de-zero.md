# Recette « asset usé de zéro » (3 à 5 passes, 10 au plus)

Quand la lire : on doit refaire seul, d'après une image concept ou une photo, un asset usé (tôle peinte écaillée et rouillée, métal terni, hublot, rivets) au niveau de l'exemple de `valeurs-machine-exemple.md`. Sans allers-retours. Cible : 3-5 passes, 10 max ; une passe = un rendu regardé.

## Règle clé (mesurée le 22/11/2026)
Ce sont les CARTES d'albédo tirées de la référence qui font le résultat ; couper le vrai déplacement 4 mm ne change le rendu que de 0,7/255 en moyenne. Donc : cartes d'abord, Bump suffit, vrai déplacement facultatif. Le « tout procédural sans carte » est INTERDIT pour une tôle peinte rouillée (échec du test de zéro). Les petits détails de géométrie se posent dès la passe 1.

## Modules (ne pas les réécrire, ne pas les modifier)
- `~/.claude/skills/blender-textures-relief/scripts/cartes_usure.py` : Python pur (numpy/PIL/scipy), à lancer HORS Blender.
- `~/.claude/skills/blender-textures-relief/scripts/matieres_usure.py` : bpy, matières.
- `~/.claude/skills/blender-modelisation-bpy/scripts/details_bpy.py` : bpy, briques et détails.
Import : `import sys; sys.dont_write_bytecode = True` AVANT, puis `sys.path.insert(0, r"<dossier scripts du skill>")` puis `import cartes_usure as cu` / `import matieres_usure as mu` / `import details_bpy as db`.
Lire le docstring de chaque module avant le 1er appel.

## Passes
- **Passe 0 (avant tout code)** : charger les skills Blender (Skill) ; REGARDER la photo en gros plan (recadrages x3) avant de coder les matières ; lister les pièces et détails visibles sur la PHOTO de référence, pas sur la planche concept : un élément absent de la photo (ex. tiroir) n'est pas posé (liste de présence, une ligne par élément : écailles à liseré, coulures, anneau terni et piqué, vitre, tambour, joint, rivets, charnière, tiroir, plaque, faces dessus/dos/flancs/socle) ; mesurer les couleurs sur la référence (peinture, rouille, métal) en sRGB.
- **Passe 1 géométrie, TOUT d'un coup** : volumes + petits détails via `details_bpy` : `panneau_dense`, `faces_cachees` (dessus, dos, flancs, socle), `hublot`, `joint_hublot`, `rivets_cercle` (+ `face_anneau`), `tambour` (ailettes), `charniere`, `tiroir`, `plaque_rivetee`, briques (`boite`, `tour`, `cyl`, `anneau`, `biseau`...). Repère unique : +Z local sort de la tôle ; un détail s'enfonce de 2 mm (`enfonce`). Rendu argile + une vue de contrôle (vue de la référence).
  Échelle sans cote : caler sur le hublot (`r_ext` 0,25 m par défaut) et en déduire la hauteur. Caméra : calage par moindres carrés sur 6 coins de la boîte avec `scripts/cam_fit.py` (6 points pixel -> lens, position, rotation_euler ; adapter PTS, H, IW/IH).
- **Passe 2 cartes** (Python, sans Blender), une carte par panneau, TOUTES les faces texturées :
  `img = cu.redresser(photo, quad_px, larg_m, haut_m, ppm)` puis `m, info = cu.masque_depuis_reference(img, couleur_peinture=None, ppm=ppm)` (ou `m = cu.masque_procedural(W, H, ppm, taux=0.35, graine=n)` pour une face non visible sur la référence ; alors peinture = `info["peinture"]` mesurée sur la face voisine) puis `E = cu.ecailler(m, ppm, graine)` puis `c = cu.coulures(E["masque"], ppm, n=(7, 9), depuis="haut", sources=None)` puis `C = cu.cartes(E, c, albedo_peinture, ppm, palette_rouille=None)` puis `cu.ecrire(C, dossier, nom)` puis `cu.planche(C, "planche.png")`. REGARDER la planche (albedo | rugosité / hauteur | masque) avant de passer à Blender ; une carte mauvaise se refait ici, en secondes.
  Avant le masque k-moyennes : reboucher hublot, charnières et pièces sombres du quad (sinon classées « rouille »), par pixels visibles tirés au hasard, marge ≥ 6 mm (`marge_mm`). Flanc fuyant < ~400 px/m : masque photo inexploitable (reflets = rouille), donc `masque_procedural` à taux faible. Albédo tiré d'une photo : `coul=None` aux coulures, `y_rouille` mesuré pour la rouille.
- **Calibrage albédo photo (avant les matières)** : vue Standard (pas AgX, qui éclaircit et désature) + clé réglée pour qu'un aplat de face rende son albédo ; mesurer avec un script de comparaison (tolérance ≤ 10 par canal), sinon régler la clé, pas les cartes.
- **Passe 3 matières** : une matière par pièce, les vraies signatures : `mu.mat_cartes(nom, dossier, prefixe, ppm=None, relief_mm=4.0, mode="bump", coord="uv"|"objet", axes, origine)` pour les tôles (flancs/dessus/dos : `coord="objet"` + `ppm`) ; `mu.mat_metal_use(nom, centre, axe, rayon, vertical=...)` pour l'anneau, les chromes ; `mu.mat_metal_depuis_cartes` pour une charnière qui rouille comme la tôle ; `mu.mat_verre_sale(nom)` ; `mu.mat_tambour_perfore(nom)` ; `mu.mat_caoutchouc(nom)` ; `mu.mat_rivet(nom)` ; `mu.mat_uni(nom, couleur, rugosite, metal)` pour un aplat. Poser chaque matière sur la pièce avant le rendu complet.
- **Passes 4-5** : gros plans sous la MÊME vue que la référence, corrections ciblées (une pièce, un défaut). Au-delà de 5 : retour à la liste de présence, jamais de retouche en boucle.

## Critère d'arrêt (rien d'autre ne vaut « fini »)
Gros plans sous la même vue que la référence ET liste de présence cochée ligne par ligne : écailles à liseré, coulures, anneau terni et piqué, vitre et tambour, joint, rivets, charnière, tiroir, plaque, TOUTES les faces texturées. Une ligne manquante = pas « fini ».

## Conduite
- Relire un fichier juste avant de l'éditer (une édition refusée « file modified since read » = un rendu perdu).
- Sauvegarde avant chaque passe ; régression constatée : retour à la version précédente.
- Code (corrigé par ailleurs, ne pas contourner) : hublot `profil='plat'` ; charnière `pions=False` ; tambour dans un caisson : caisson sans face avant ; `mat_verre_sale(..., ombre=False)` (visible_shadow=False) sinon tambour noir ; axe miroir `'-y'` de `mat_cartes` : origine = bord droit de l'image.
- Rendu > 60 s : arrière-plan (règle de la fiche agent).

Retours et pièges de `details_bpy` : `~/.claude/skills/blender-modelisation-bpy/references/details-bpy-signatures-et-pieges.md` (lire avant la passe 1).
Réponses par défaut quand on travaille seul (ne pas s'arrêter pour demander) et limites connues des modules : `solo-defauts-et-limites.md` (à lire en passe 0).
Valeurs numériques de la machine (à remesurer pour un autre asset) : `valeurs-machine-exemple.md`.
