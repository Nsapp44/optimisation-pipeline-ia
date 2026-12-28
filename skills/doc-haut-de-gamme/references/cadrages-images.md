# Vérifier les cadrages d'images

**Quand la lire** : avant de dire une page finie, et avant d'envoyer un PDF (complet, compressé ou « léger »), dès que le document contient des photos.

Deux défauts passent inaperçus sur une vue d'ensemble de la page : un sujet coupé par le recadrage, et une photo floue après compression. Ils ne se voient qu'en zoom sur la vignette, d'où ce contrôle à part.

## 1. Sujet entier (recadrage)

Images concernées : toutes celles dont le cadre n'a pas le format de l'image (`object-fit: cover`, `object-position`, `background-size: cover`, rognage dans un .pptx).

- Lister ces images (Grep `object-fit|object-position|background-size` dans le HTML/CSS).
- Pour chacune, mettre côte à côte la vignette rendue et l'image d'origine.
- Le sujet doit être entier : objet, maquette, bâtiment, produit, personne. Rien de coupé en haut, en bas ni sur les bords. Cas le plus piégeux : l'objet entier photographié sur fond, dont le pied ou le sommet disparaît.
- Si c'est coupé, dans cet ordre :
  1. changer la position (`object-position`) ;
  2. changer le format du cadre, ou passer en `contain` sur un fond assorti ;
  3. prendre une autre image du même projet.
- Seule exception : une image sans sujet délimité (matière, texture, ambiance, fond perdu). Un objet entier sur fond n'en fait jamais partie. L'exception se dit dans la liste des écarts.

## 2. Netteté à la taille imprimée

- Résolution effective = pixels de la source / taille imprimée en pouces (mm / 25,4). Seuil : ≥ ~150 dpi pour une photo.
  Exemple : image de 1200 px de large imprimée sur 180 mm → 1200 / (180 / 25,4) ≈ 169 dpi, correct. La même sur 297 mm → 103 dpi, trop peu : réduire le cadre ou changer de source.
- Si l'image est recadrée, compter seulement les pixels visibles, pas ceux de la source entière.
- PDF compressé ou léger : c'est un autre fichier, à contrôler lui aussi. Le rééchantillonnage des photos ne descend pas sous ~150-200 dpi. Repère mesuré : 110 dpi en JPEG q58 = photos visiblement floues ; 200 dpi en JPEG q75 = net et encore léger (2,4 Mo).
- Lire le réglage dans le script d'export (dpi, qualité JPEG) et l'écrire dans le rapport.

## 3. Regarder en vraies captures

- Rendre en PNG les pages de CHAQUE PDF livré (pas seulement la source HTML), à ~200 dpi, avec PyMuPDF (`import pymupdf` ; `page.get_pixmap(dpi=200).save("p01.png")`), présent sur ce poste ; `pdftoppm` n'y est pas.
- Découper ou zoomer sur chaque photo, ouvrir le PNG avec Read et le regarder. Jamais de mémoire, jamais d'après le CSS seul.
- Après une correction : refaire la capture de la vignette corrigée et la regarder.

## Ce que dit le rapport

Une ligne par image à problème : page, fichier, défaut (coupé en bas, flou…), correction faite. Puis : nombre d'images contrôlées, réglage de compression de chaque PDF, chemins des PNG regardés. « Aucun défaut » se dit aussi, avec les chemins.
