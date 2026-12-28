# Pipeline « un asset à la fois » (16/11/2026, retours de l'utilisateur)

Pourquoi : modéliser dans la scène finale cache les défauts et coûte 10 min par rendu. Un asset isolé se rend en 10-70 s, de près.

## Boucle (dans l'ordre)
1. **Comprendre l'objet AVANT de modéliser** : écrire 3 lignes « qu'est-ce que c'est ? à quoi ça sert ? de quelles sous-pièces il est fait ? » (ex. console = plaque percée + fond + cadre à vis dans les coins + vitre d'écran creusée + touches + bouton). Le « à quoi ça ressemble » seul fait oublier des pièces et poser les détails au mauvais endroit.
2. **Regarder de vrais exemples** : 3-5 photos/références de l'objet réel (recherche web, ArtStation, photos en situation), les citer dans le SUIVI. Noter fonction, matières, détails d'usure typiques. Un LCD éteint n'est pas forcément vert : gris pâle, contour noir.
3. **Zooms de référence GPT par asset**, sur la même page de rendu (images passées en chemins RELATIFS au dossier de lancement ; vérifier l'image rendue et le log, l'appel ramasse le dernier PNG).
4. **Studio isolé** : itérer en gros plan, comparer au zoom de référence.
5. **Scène finale à la fin seulement** (plan 1), une fois l'asset validé.

## Règles de forme (retour console, l'utilisateur)
- Pas de volumes trop carrés : arrondir plaques, touches, cadres (rayon > 0). 
- Un écran est RENFONCÉ : plaque percée + vitre reculée derrière + lunette ; pas une plaque posée dessus.
- Les vis sont dans les coins du cadre, sur la matière qu'elles tiennent, pas flottantes à côté.
- Plastique vieilli : couleur fatiguée, jaunissement, rayures, pas de brillant neuf.
- Post-apo = toutes les matières portent l'âge (saleté dans les creux, rayures, rouille), pas seulement la peinture principale.
- Les petits éléments se soignent : la caméra s'approche.

## Priorités
Objets principaux d'abord (machine : hublot, console, intérieur en parallaxe ; bancs ; néons). Panière, tuyaux, tissus, sol : simples, peu de temps.

## Pièges mesurés
- Image procédurale créée par `bpy.data.images.new` : `foreach_set` exige un float32 contigu (`np.ascontiguousarray(..., dtype=np.float32)`), puis `img.update()` et `img.pack()` ; sinon image noire sans erreur. Contrôler la moyenne des pixels.
- Remplacements textuels dans un script : vérifier par grep que la valeur a bien changé (le rendu identique = remplacement raté).
- Un hublot trop brillant : monter la rugosité, baisser le reflet, plus de transparence ; juger sur crop.

## Ajouts 16/11 (état des lieux : 16 recherches ; idées reprises de colinurbs/claude-modeling-skills MIT, majidmanzarpour/blender-game-skills MIT, tyohnn/image2blender Apache-2.0, hidcc/blender-reference-build MIT)
1. **Fiche d'asset écrite AVANT toute géométrie** : fonction de l'objet, arbre de sous-pièces (console, monnayeur, porte, hublot, joint, cuve, façade, pieds), une ligne par pièce : matière / fonction / comment elle s'use. Cotes réelles (SC20 : 26" large, cuve Ø 21", porte 11 5/8", bas de porte à 14 3/8" du sol ; sources divergentes). Toute constante = « mesurée (vue citée) » ou `# inferred`.
2. **Regarder de VRAIS exemples** : le chercheur-web rend du texte, pas des images. Pour voir : navigateur intégré, recherche d'images, capture, Read, planche rangée dans `ref/`. LCD éteint : échantillonner la couleur sur une vraie photo (gris pâle, vert-gris ou bleu), cadre noir mat. Un écran à lettres = module caractères (rangées de cases), pas du 7 segments : [NV] jusqu'à vérification sur photo.
3. **Checklist de détails** cochée pièce par pièce : vis aux coins, joints et plis du joint de porte, pieds, bords arrondis, étiquettes, trous de fixation, jeu entre pièces.
4. **Ordre fixe** : blockout, masses secondaires, pièce héros, pièces répétées, détails ; plus de primitive nouvelle après la silhouette.
5. **Matières par étapes** : argile, mécanique sombre, peinture, plastiques, métaux, verre, émissifs ; base contrôlée avant vieillissement.
6. **Vieillissement = cause + lieu** : usure sur arêtes convexes et contacts, saleté dans les creux et vers le bas, moisissure dans les plis du joint, cassé par du bruit. Ordre : usure, rouille, saleté, poussière. Commencer plus léger.
7. **Hublot** : verre mince (Glass + Transparent par Light Path, sans caustiques), saleté sur la rugosité (0,2-0,4) pas sur la couleur ; tambour réel derrière le verre avant tout parallax. Plastique jauni : crème vers jaune-ocre selon l'exposition, rugosité plus haute (principe, à tester).
8. **Boucle bornée** : 2 relances max par erreur, retour à l'état précédent si la correction casse le rendu, rapport « colle / dévie / déduit ».
9. **Éclairage : le studio est NEUTRE** (une lampe blanche, fond gris, pas de néons ni brume ni exposition de scène) : couleurs et contrastes diffèrent du plan 1. Un asset n'est « validé » qu'après un rendu sous la lumière de la scène (`asset_studio.py <nom> --scene`), puis plan 1. Les émissions posées pour contourner un bug (ex. LCD à 0,6 quand l'image était vide) se retirent une fois le bug réglé.
10. **Preuve de « fini »** : planche côte à côte + liste des écarts, jugée à la distance de caméra la plus proche. Relecteur à regard neuf (agent `relecteur`, à qui l'on donne les chemins des PNG) avant « fini ».

## Règles d'audit m43-m46 (hublot, validées par l'utilisateur le 21/11/2026)
Pourquoi : 4 passes (m43-m46) sans gain réel, mesures qui ne séparaient pas l'avant de la réf, matières mélangées. Les règles matière (3, 4, 5) sont dans `~/.claude/skills/blender-textures-relief/references/regles-matiere-audit.md`.
1. **Une mesure ne vaut que si elle sépare l'avant de la réf** : avant de câbler, vérifier que chaque métrique donne des valeurs DIFFÉRENTES sur la réf et sur le rendu actuel ; sinon changer de métrique (elle ne guidera rien).
2. **Porte 3 commence par des crops natifs réf/rendu du même endroit + une liste écrite de ce qui diffère** ; la passe ne traite que la ligne la plus fausse de cette liste.
6. **Colonne réf obligatoire** dans chaque planche et chaque JSON de mesure (voir `blender-planches-reference`) : jamais comparer seulement à l'ancien rendu (cible qui dérive).
7. **Échelle de la réf mesurée sur une cote connue** (ex. diamètre de cuve, largeur de porte) avant toute mesure en mm ; sinon écrire l'incertitude (± %) dans le JSON.
8. **Mot de l'utilisateur sans pixel correspondant** sur l'asset (ex. un terme qui ne désigne rien de visible) : pop-up `AskUserQuestion` avec crops annotés (numérotés) AVANT de modéliser ; jamais deviner.
9. **Pavé de dosage** (`blender-textures-relief/references/pave-dosage.md`) : ne se lance qu'après avoir vérifié qu'aucun biais fixe (cadrage, exposition, fond, échelle, mapping) ne pèse plus que l'écart de dose entre variantes ; sinon corriger le biais d'abord.
10. **Vérif de câblage SANS rendu (< 30 s) obligatoire avant tout lot** : script qui liste les nœuds/liens, valeurs et images chargées (pas noires), cartes distinctes par matière. **Le jugement visuel de l'utilisateur prime sur toutes les mesures** : mesure verte + l'utilisateur « faux » = on a la mauvaise mesure (règle 1).
