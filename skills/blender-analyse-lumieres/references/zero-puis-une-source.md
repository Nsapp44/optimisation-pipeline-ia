# Zéro puis une source : méthode mesurée (26/11/2026)

## Méthode
1. Rendu ZÉRO (toutes sources, émissions, monde à 0) : doit être noir (m60 : moyenne 0,004). Sinon une source cachée subsiste.
2. Ajouter UNE source par rendu, mêmes réglages (100 %, 48 spp, ~20 s). Mesurer par zone médiane/p95 contre le concept, résidu flou, brûlés.
3. Garder si la zone visée se rapproche sans dégrader une autre ; sinon retour arrière et changer d'approche (pas de dosage x10 à l'aveugle).
4. Carte de résidu concept - rendu, flou gaussien 14 px PAR CANAL, panneau « teinte de la lumière manquante » en linéaire :
   la teinte du manque désigne la source responsable (m60 : manque jaune-vert [1 ; 0,8-0,97 ; 0,3] partout = teinte du tube,
   donc pas de source hors cadre à inventer ; orange local = enseigne ; neutre = extérieur).

## Leçons chiffrées
- Rebond de la source principale : branche « scène » du tube (M54_scene 4 → 40) : cône 0,187 → 0,243 (concept 0,228), halo 0,042 → 0,084 (0,155), 0 % brûlé. Règle le cône et le halo, PAS la salle (sol_avant x0,03, machines x0,05).
- Extérieur derrière la vitre (area 200 W, 1,9 x 4,2 m, x 1,30, fonds k=1) : vitre_ciel 0,097 → 0,141 (concept 0,150), vitre_bas 0,129 (0,111) ; salle quasi inchangée (mur_fond_g 0,011). Mais crop : teinte trop bleue et plate face au concept gris chaud : luminance juste ne suffit pas, regarder la teinte. Le juger sur les zones côté vitre, jamais sur la médiane de la salle.
- Tube + extérieur (B1) : résidu image 0,1024 (tube seul) → 0,0860, 0 % brûlé.
- `visible_shadow=False` sur le verre : test non concluant, `window_glass` était DÉJÀ sans ombre dans la base ; lister l'état avant de « corriger ».
- RÈGLE DURE (26/11) : AUCUNE fausse lumière ajoutée (pas de lampe « salle » inventée). Seule exception : une aide « brillance » intentionnelle, déclarée comme telle, sans effet diffus.
- Salle encore à x0,03-0,3 du concept avec tube + extérieur : AVANT de soupçonner une source manquante, rendu ARGILE (Base Color 0,5, métal 0, émissions/verres/volumes intacts). m61 : argile = résidu 0,086 → 0,058, sol_avant 0,007 → 0,174 (concept 0,135) ; métal 0 seul = aucun effet. Cause = albédos écrasés (multiplications en chaîne ×0,02 / ×0,3), donc porte 3, pas les sources. Reste x1,5-3 sur les murs à albédo 0,5 : manque de second ordre, à mesurer après correction des albédos.
- Monter la dose du tube (x4, x16) pour éclairer la salle : le cône et le halo brûlent avant (brûlés 0,09 % / 0,33 % contre 0,04 % ; cône x1,7-2,9) ; baisser l'aura (0,12 → 0,03) ramène le cône à 0,305 sans changer les brûlés. Mauvais levier.
- Attribution par teinte (3 teintes pures, 3 canaux) : résidu ≈ 0 est automatique, ne prouve pas l'absence d'une 4e source ; la part « enseigne » loin de l'enseigne = albédo chaud.
- Brûlés : compter au canal MAX >= 0,98 (un orange sature le rouge avant la luminance).

## Pièges
- Area tournée y -90 (émet vers +X) : `size` (X local) devient la HAUTEUR monde, `size_y` la largeur. 4,2 m en `size` = panneau qui passe sous le sol. Toujours asserter la direction (`matrix_world.to_3x3() @ (0,0,-1)`).
- Area vue à travers le verre = panneau blanc : `visible_camera/transmission/glossy = False`.
- Énergie animée par DRIVER, pas par clés : chercher `animation_data.drivers` avant les f-curves (m55 : `(300 if frame >= 205 else 140) * f`). Corriger l'expression de la seule branche visée ; m60 205 : 300 → 141 W, brûlés 0,553 → 0,050 % (concept 0,043) ; image reste HORS_NUIT (0,384) à cause de l'exposition 0,78 animée, hors périmètre lumière.
- Commentaire `#` inséré au milieu d'une ligne à `;` : la suite (`= E; color = ...`) est neutralisée, l'area reste à 10 W alors que le log affiche la variable. m60 : 4 rendus « 200 W » faux. Toujours `assert ld.energy == E` et lire l'énergie RÉELLE dans le journal de câblage.
- `ray_cast` ne voit pas les objets cachés dans la vue : lister aussi par boîte englobante.

## Leçons m62 (26/11/2026) : remonter les albédos sans toucher aux lumières
- Un albédo se juge contre un rendu argile gris 0,5 avec les MÊMES lumières : zone sous l'argile = albédo effectif < 0,5 (marge) ; argile elle-même sous le concept = manque de LUMIÈRE, à rapporter, jamais compensé par l'albédo.
- Dans une chaîne de Mix (peinture/plâtre + AO + bruit), le facteur exposé (Mix.001) n'est pas forcément dominant : P1a/P1b sans effet ; multiplier la Base Color FINALE (Vector Math SCALE) puis borner (MINIMUM 0,8) garde toutes les textures.
- Cartes sRGB tirées d'un concept nocturne = trop sombres (sol p50 ~0,02 linéaire) : x4 rend le damier lisible sans gris plat.
- Teinte : comparer le rapport des MOYENNES de canaux (pas la médiane des rapports pixel, quantifiée en 8 bits dans le noir) entre argile, rendu et concept : b/v argile ~ concept = cartes ; argile bas = sources.
- Spéculaire du sol (masque*0,5 + 0,5) : reflets réels des lampes existantes, sol_avant x0,28 -> x0,79, 0 % brûlé ; brillance déclarée, sans diffus.
- Pièges : fichier .py avec BOM -> lire en utf-8-sig avant exec ; str.replace avec un « old » vide insère partout (fichier x100).

## Leçons m63 (26/11)
1. Mesurer la teinte par le rapport des moyennes de canaux, pas par la médiane pixel (quantifiée dans le noir).
2. Une carte chaude rendue à b/v 0,2 = des sources jaune-vert : corriger la lumière, pas l'albédo.
3. Plafonner un albédo par max(r,g,b) garde la teinte mais est un changement à part entière : l'isoler.
4. Un blend sauvé n'a pas les réglages de rendu : pour le rejouer, imposer seed, spp, adaptive, pourcentage.

## Leçons m64 (26/11)
- Séparer « tube vu » et « tube éclairant » : Mix RGBA sur l'émission piloté par Light Path **Is Diffuse Ray** (gris de même luminance pour le diffus). Is Camera Ray fait perdre l'aura verte (glossy/brume repassent neutres).
- Un lot copié peut écrire dans l'ancien dossier (png() pointait vers m60/) : grep des chemins de sortie avant le premier lancement.
- Seuil « cône ≤ x1,16 » : relever d'abord la valeur de la base (m62 = x1,162) avant d'appeler un candidat bloqué.
