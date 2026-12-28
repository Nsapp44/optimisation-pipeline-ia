# Dosage d'un émetteur visible (néon, tube, enseigne)

À lire AVANT de régler un néon, un tube, une enseigne ou toute source visible dans l'image, et dès qu'un rendu surexpose les sources par rapport à la référence (trait trop épais, cœur blanc, lueur double, beaucoup de pixels brûlés).

Cas d'origine (14/11/2026) : sur le concept, l'enseigne orange = trait de 2,4 millièmes de la largeur d'image, orange saturé, 0,1 % de brûlés. Notre rendu : 15,6 millièmes, cœur blanc, 10 % de brûlés, lueur double. Après dosage : 4,2 millièmes, 0 % de brûlés, cœur orange, lueur 0,127 (concept 0,108).

## 1. Mesurer avant de toucher
Mesurer la référence ET le rendu avec le même script et la même boîte :
- largeur du trait à mi-hauteur, en millièmes de largeur d'image ;
- % de pixels > 0,95 (brûlés) et % > 0,5 ;
- couleur RGB du cœur ;
- lueur de l'anneau autour du trait.

Écrire les cibles chiffrées tirées de la référence AVANT toute modification.
Script de mesure non fourni dans ce dépôt : mesurer la largeur du trait, les brûlés, le cœur et la lueur sur la référence et sur le rendu.

## 2. Doser la force et la taille, jamais l'exposition
- Régler la FORCE et la TAILLE de la source ; jamais l'exposition ni le tone mapping.
- Garder force × luminance(couleur) SOUS le seuil du glare/bloom du compositeur : le glare lit le linéaire avant exposition. Au-dessus, le trait s'élargit et le cœur vire au blanc en AgX.
- Une couleur saturée doit rester sous la saturation pour garder sa teinte : cœur blanc = trop fort.

## 3. Géométrie d'abord
Projeter le diamètre du tube en pixels (rayon projeté à la distance caméra) et viser l'épaisseur du trait de la référence. Réduire le rayon avant de baisser la force.

## 4. Trait encore trop large : décomposer
Couper UNE cause par sonde : glare, aberration chromatique, profondeur de champ, filtre de pixel, débruiteur. Largeur mesurée sur le cas d'origine : glare 7,3 ; géométrie du tube 4,6 ; saturation AgX + filtre de pixel + débruiteur ~2,7 ; aberration chromatique 1,0 ; profondeur de champ négligeable (millièmes). Sous ~2 px, le plancher vient du post-traitement global : c'est une décision de l'utilisateur, pas un réglage de l'émetteur.

## 5. Émetteurs liés
Baisser du MÊME rapport les émetteurs liés : halo / lampe d'appoint, coulures, reflet dans la vitre, lampe de rebond. Sinon la lueur reste surexposée alors que le tube est juste.

## 6. Réflexe anti-surexposition
- En cas de doute, partir SOUS la référence et monter.
- % de brûlés supérieur à celui de la référence dans la boîte de l'émetteur = passe refusée.
- Après chaque itération : même script + une paire de crops référence | avant | après.
