# Intégrer un objet à nous dans une photo ou un décor

Quand la lire : produit ou rendu Blender à poser dans une photo, échelle fausse, objet penché ou déformé par GPT.

## Règle (17/12, validée le 19/12)
**GPT ne peint que le décor, il ne touche jamais l'objet**.
- **Appel neuf à chaque essai**, avec le guide et la consigne complète. Ne jamais lui redonner une plaque à modifier.
- L'objet est le rendu Blender exact, collé par les outils mesurés. Ni ombre peinte ni montage PIL bricolé à la main.

## Échelle
GPT ne connaît pas les tailles : les donner chiffrées et ancrées sur le guide, avec le dégagement voulu (« 10 cm d'air avec le mur »). Vérifier contre un objet connu du fond (vase, table, porte).

## Pose
- Objet penché : chercher d'abord une inclinaison dans le script Blender (cas du 14/12 : 25° de tilt). Redresser l'image en 2D après coup marche mal (défauts au contact du socle).
- Objet posé naturellement sur son plan, à sa taille réelle, centré sur le support (point bas au milieu, jamais vers l'avant).
- Vue qui a plu pour un objet rond : trois quarts, lacet ~35 à 45°, face coupée tournée sur le côté, jamais « regard caméra ».
- Éviter « slightly tilted » dans une consigne GPT.
- Décor crédible : pour des maquettes de produit, socle, stèle ou colonne claire plutôt qu'un buffet.

## Caméra calée sur une photo de fond
- `solvePnP` (OpenCV, IPPE) sur les 4 coins du plateau en pixels + cotes réelles du socle ; focale choisie par les arêtes verticales. Plus de plongée (~30°) : orbiter autour du centre de l'objet. Autre voie : à l'œil, ou fSpy (GPL-3.0) sur les points de fuite.
- Piège : `bound_box` en repère monde d'un objet tourné est agrandie (0,45 → 0,54 à 13°), ne pas en déduire la taille.

## Ancienne méthode, remplacée
Le 13/12, GPT recevait la scène et l'objet et faisait lui-même la photo. Ne plus l'utiliser : il réinterprète toujours un peu l'objet.
