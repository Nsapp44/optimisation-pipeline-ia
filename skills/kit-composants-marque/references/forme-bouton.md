# Forme du bouton : grammaire, pièce, signature

Quand la lire : une fois la piste choisie, dès qu'on dessine la silhouette d'un bouton, d'un champ ou d'une carte ; en relecture quand un bouton « fait bizarre » ou générique. Les états et la recette sont dans `boutons.md`. Ces règles finissent une forme ; elles ne trient pas les idées pendant la recherche.

## Règles dures (retours, 05/12/2026)
- **Forme de base tirée du logo** : la silhouette du bouton vient d'une primitive du logo (angle, coupe, pièce, jeton). Pilule et chevron standard interdits, sauf s'ils viennent eux-mêmes du logo (le dire dans « Dérivé de »).
- **Une seule grammaire de forme par élément** : une seule coupe, toujours au même endroit, même taille relative, angles constants dans tout le kit. Jamais de coupes dans plusieurs coins.
- **La coupe ou l'ornement est la place d'une pièce qui bouge à l'état** : au repos la pièce est posée (joint fin), au survol/focus elle s'écarte, à l'appui elle revient. Sur un élément plein ou une carte, pas de pièce « tache » au repos.
- **Aucun ornement qui ne serve pas d'état** : s'il ne bouge ni ne change à aucun état, il part.
- **Pas de reste de « plan technique »** : ni fil, ni point de légende, ni trait pointillé d'annotation, ni cote sur un trait (une perforation ou une couture tirée d'un objet de la marque reste permise, en SVG : `anti-ia.md`) ; pas d'icônes en fragments (silhouette complète toujours lisible).
- **Témoin « par défaut »** : chaque piste montre à côté le même bouton en version générique (rectangle arrondi standard, même libellé). Si on ne voit pas la différence, la piste est refusée.
- **Chaque bouton conçu seul**, avec son histoire d'une ligne liée à l'entreprise, au moodboard et au logo (ex. « la pièce du cube qui se pose quand on valide »).

## Signature de marque sans casser l'affordance
On doit toujours voir que c'est cliquable : forme fermée, libellé centré, contraste, curseur, état pressé.

**Exception, bouton-icône nu (pas une règle à durcir)** : un bouton peut n'être QUE la silhouette de ce qu'il représente, sans cadre ni forme du kit (panier, compte, réglages en en-tête, barre d'outils, fermer). C'est souvent plus propre que d'encadrer. Le contour n'est pas obligatoire ; le kit s'applique aux boutons à libellé et aux sélecteurs, pas à chaque picto. Reste obligatoire : `aria-label`, zone 44 px, survol/actif/focus visibles (couleur du picto, anneau de focus), même trait et même famille pour les pictos voisins ; un compteur (pastille) peut reprendre la coupe du kit.
- Porter le trait sur un **détail** : coin coupé, encoche, perforation (SVG, voir `anti-ia.md`), surpiqûre, ombre portée nette décalée, épaisseur de bord, texture discrète du fond.
- Primaire et secondaire diffèrent par le poids (plein vs contour/matière), pas seulement par la couleur.
- Ne pas déguiser un bouton en carte ou en texte ; ne pas donner à un élément non cliquable (badge, prix) la forme d'un bouton : une matière pour « ce qu'on clique », une autre pour « ce qu'on lit ».
- Lien vs bouton : `<a>` navigue, `<button>` agit ; le style suit le rôle.
