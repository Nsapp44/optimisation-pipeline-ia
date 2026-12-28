# Placer puis ajuster les lumières

Quand le lire : une fois le tableau d'inventaire écrit (`inventaire-sources.md`), pour poser les lumières et les caler sur le concept.

## Passe 1 : placement (scène neutre, rendu argile)
- Assets déjà en place, matériau gris unique, aucune lumière parasite.
- Poser une source du tableau à la fois, dans l'ordre : extérieur, luminaires, néons/écrans. Un rendu de contrôle après chaque source.
- Luminaire visible allumé au concept : vérifier que le mesh émetteur existe, force > 0, et qu'il est visible dans le rendu (sinon corriger l'émetteur, pas ajouter une lampe à côté).
- Préférer area/soft grande et éloignée ; éviter point/spot petit et fort (brûle les machines).

## Passe 2 : ajustement par mesure
- Luminance Rec.709 médiane par zone (grille, ex. 3 x 3 + haut/bas), rendu ET concept ; rapport rendu/concept par zone, cible 0,8-1,25.
- Zone hors cible : agir sur la source qui l'explique selon le tableau (puissance, taille, distance), jamais l'exposition globale, un gain post ou une lampe d'appoint.
- Zone du haut trop claire alors que le concept est sombre : chercher la light non justifiée (symptôme classique) et la supprimer.
- Contrôles de seuils (noir, brûlé, plat, nuit) : voir le skill `blender-lumiere-fidelite`.

## Sol brillant / mouillé
- Rugosité basse (~0,05-0,2 selon le concept), réflexions activées.
- La lumière extérieure doit entrer par les vitres ET frapper le sol : sans source qui vise le sol, pas de reflets.
- Vérifier le damier brillant comme dans le concept (crop sol, rendu vs concept).

## Teintes
- Teinte (ex. verte) trop forte : baisser l'intensité de cette source seule. Ne jamais corriger la teinte globale.

## Rapport
Tableau avant -> après par zone (rapport de luminance), liste des sources allumées, éléments inexpliqués et leur identification, paire de crops natifs.
