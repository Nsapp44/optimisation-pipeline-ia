# Contrôle de rendu et conduite de la porte 2

Quand la lire : avant de juger un rendu de lumière, ou en préparant une passe de porte 2. [V] = utilisé chez nous. [NV] = non vérifié.

## Contrôle chiffré
- Script non fourni dans ce dépôt. Mesure : luminance Rec.709 sur valeurs affichées 0..1. [V]
- Verdicts : NOIR (moyenne < 0,05), BRULE (> 5 % de pixels > 0,98), PLAT (écart-type < 0,02), HORS_NUIT (avec `--nuit`, moyenne hors 0,08-0,25), OK. Code de sortie 1 si une image n'est pas OK. [V]
- Contrôle 5 plans : rendre les 5 plans en 960x540, 96 échantillons, puis les comparer à la passe précédente. [V]
- Autres témoins : écart global de couleur dE (témoin, pas cible) ; barycentre de lumière (cible du cas d'origine 53,9 / 52,1) et rapport haut/bas. [V]

## Lumières à faire suivre quand un objet est déplacé (exemple)
P12_tube_vert, glow_pt_tube, cone_brume, glow_tube_*, lumières des machines, P23_neon_halo, P25_reflet_banc, P18_banc_orange. Pour un autre projet : lister les lumières nommées d'après l'objet avant la passe.

## Nuit et plans protégés
- Un plan « protégé » (tolérance de luminance contre un ancien rendu) ne l'est que jusqu'à la fin de la porte 1 ; une cible qui est un de nos anciens rendus pousse à compenser : le signaler à l'utilisateur.
- Plans 2-3 jamais noirs. Plans de nuit : `--nuit`, viser 0,08-0,25.
- Le contrôle de sous-exposition de nuit n'existe dans aucun dépôt public lu : c'est notre script qui le fait.

## Test de silhouette
Image réduite en gris : si la zone d'intérêt ne se lit plus, l'image est plate, même si le contrôle dit OK.

## Sources du contrôle
Idée `verify_render` du dépôt MIT MartinRapcan/blender-claude-skill ; seuils adaptés et code écrit chez nous.
