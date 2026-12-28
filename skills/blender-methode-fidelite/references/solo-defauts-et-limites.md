# Travail seul : réponses par défaut et limites des modules

Quand la lire : en passe 0 de la recette `asset-use-de-zero.md`, et dès qu'on hésite à s'arrêter pour demander quelque chose à l'utilisateur.

## Réponses par défaut quand on travaille seul (ne pas s'arrêter pour demander)
- Concept étiré : garder les proportions relatives.
- Concept contre photo de référence : le concept pour le dessin, la photo pour la caméra et les faces non vues.
- Un seul exemplaire de l'asset.
- Petit élément non identifiable : la forme la plus simple qui a la même silhouette.
- Règle de matière impossible à appliquer seul (triptyque, pavé de validation, texture CC0 à télécharger) : variante solo, couleurs mesurées sur la photo de référence.
- Pièce de matière inconnue : laiton/cuivre terni pour un bouton, chrome terni pour une ferrure.
- Régression constatée : retour à la version précédente.

## Limites connues des modules
- Piqûres et éclats un peu denses par défaut.
- Les filets fins de rouille sont perdus par l'ouverture de 3 px de `masque_depuis_reference`.
- `masque_depuis_reference` peut se tromper de classe peinture/rouille : passer `couleur_peinture`.
- Curseurs de `mat_metal_use` (terni, piqures, rouille, coulures) validés seulement à 1,0.
- `depuis="bas"` et `sources` de `coulures` non testés.
