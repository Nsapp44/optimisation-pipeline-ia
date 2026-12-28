# Valeurs d'un asset usé (machine rouillée), EXEMPLE

Quand la lire : pour fixer un ordre de grandeur en passe 2-3 de la recette `asset-use-de-zero.md`. Exemple, à remesurer pour un autre asset (couleurs, densités, tailles) : ne jamais les recopier sans mesurer la référence.

## Cartes (cartes_usure.py)
- Densité : 1700 px/m.
- Palette rouille (sRGB 0-255) : profond 33,23,16 ; rouge 50,32,21 ; moyen 58,41,27 ; gris 50,43,35 ; coulure 48,35,24.
- Piqûres : ~140 par m2 ; coulures : 7 à 9 par panneau.
- Relief : 4 mm (Scale ; marche réelle ~0,25 mm), Bump suffit.

## Matières (matieres_usure.py)
- Specular IOR Level 0 sur la rouille (le spéculaire 0,5 la fait virer au rose).
- Anneau chrome #86847A, terni #443E36 ; rugosités : métal 0,21-0,35, terni 0,58, rouille 0,70-0,90 ; metallic binaire (1 si pas de rouille, 0 sinon).
- Verre : Transmission 1, IOR 1,12.

## Détails (details_bpy.py)
- 10 rivets autour du hublot (rayon 4,6 mm) ; 3 ailettes de tambour ; détail posé s'enfonce de 2 mm dans la tôle.
