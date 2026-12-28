# Placement des textures : prévenir le « fading » (étirement / estompage)

À lire AVANT toute passe de texture, et dès que l'utilisateur voit des textures qui s'estompent, s'étirent ou traînent (cas du 24/11/2026).

## 1. Porte obligatoire : rendu damier
- Avant de poser les cartes : remplacer chaque matériau par un damier dans la MÊME source de coordonnées que la vraie matière (UV ou Object), même caméra que la mesure. Script : `~/.claude/skills/blender-textures-relief/scripts/damier_uv.py` (`damier({objet: ("UV", (u, v)) ou ("Object", (s,))})`).
- Crops natifs de TOUTES les zones : bord droit, bord gauche, dessous, parois intérieures et cachées, raccords entre pièces.
- Critère : cases régulières, de taille constante, sans étirement ni traînée. Sinon pas de texture, on corrige d'abord le mapping.

## 2. Cause vérifiée (canette)
Sur le corps, le damier UV est régulier : l'UV du corps n'était pas fautive. Le « fading à droite » venait de la paroi intérieure du rebord du fond : la projection UV plane l'étirait en traînées horizontales.
Règle : toute paroi ou face courbe, ou presque perpendiculaire au plan de projection, a sa propre bande UV (ou une projection cylindrique), jamais la projection plane du fond. Ne pas incriminer l'UV d'une pièce avant d'avoir regardé les parois voisines.

## 3. Faits du code (`scripts/matieres_usure.py`, lecture du 24/11, non modifié)
- `mat_cartes` : coordonnées `uv` par défaut (l.151, 158) ; `_charge` : extension EXTEND par défaut (l.116), REPEAT seulement en mode objet (l.169, 192).
- Bruits fin / grain / piqûres / rg : Object planaire même sur cylindres (l.239-295).
- `mat_verre_sale`, `mat_tambour_perfore` : aucun vecteur de coordonnées lié (l.322-343) ; non vérifié.

## 4. Règles
- EXTEND interdit en UV hors du bord volontairement traité : il étire le dernier pixel (traînée).
- Un seul mapping par type de pièce : cylindrique pour tube / canette, UV pour tôle ; pas de mélange sur une même pièce.
- Avant REPEAT : vérifier le raccord des bords de la carte (sinon couture visible).
- Contrôler en crop natif les bords de masque (fondu) : un masque qui s'estompe peut ressembler à du fading.
- Leçon luminaire p3 : passer en coordonnées locales a corrigé des tubes rayés.
- Pièces de révolution ou lèvres : voir aussi `regles-matiere-audit.md`.
