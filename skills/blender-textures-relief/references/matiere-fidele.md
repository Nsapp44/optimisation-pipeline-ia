# Matière fidèle au concept : procédure de référence réelle

Quand la lire : avant TOUT matériau d'un asset dans une scène Blender refaite d'après un concept (porte 3).

## Pourquoi
Poids d'une scène fidèle : ~40 % lumière, ~40 % matériaux, ~10 % placement, ~10 % modélisation. Les matières ne se règlent jamais à l'aveugle par curseurs ni fiches.

## Procédure (dans l'ordre)
1. Lire la matière sur le concept : couches, creusé/extrudé, rugosité, reflet, absorption.
2. Chercher de VRAIES références sur internet (photos, textures CC0 Poly Haven / ambientCG). Téléchargement libre (05/12), licence citée ; on part de la texture existante, jamais d'un shader inventé.
3. Donner ces références + le crop du concept à GPT pour obtenir une planche à plat dans le style du concept : `appel.ps1 -Fiche fiche_texture.txt -Image -Images a.png,b.png` (modèle : celui du skill `codex-gpt`, un appel à la fois).
4. Piloter couleur + rugosité + relief par UN seul masque issu de cette image.
5. Ajouter une couche de vieillissement commune à tous les assets.
6. Montrer à l'utilisateur un pavé triptyque (concept | référence réelle | rendu) avant l'objet entier.
7. Prouver le relief en gros plan, lumière rasante.

## Échec
2 passes sans gain : améliorer le skill, puis repartir de zéro. Maximum 5 passes.

## Leçons mesurées (pavé passe B, 15/11/2026)
- Mesurer la cible sur l'élément seul (quadrilatère redressé), jamais dans une boîte qui touche sol ou socle sombre : rouille 24 % -> 39 % une fois le bas retiré.
- Séparer peinture / rouille par Otsu sur la SATURATION, pas sur la luminance (concept étalonné chaud : 90 % classé « non-peinture » au seuil de luminance).
- Teinte de peinture = « peinture stricte » (non-rouille, saturation < 0,30, tiers clair) : sinon la rouille sombre la contamine (26/16/7 contre 77/71/56).
- Albédo de rouille ancré sur une photo CC0, chroma de peinture prise au concept, rapport de luminance peinture/rouille calculé en LINÉAIRE.
- Comparer un profil vertical en 8 bandes en plus de la couverture globale (montre d'où monte la rouille).
- Une cible HSV (V >= 0,2) dépend de la lumière : la mesurer sur masque à plat, studio ET scène. Ex. : 37 % à plat, 27 % studio, 0 % en scène trop sombre = problème de porte 2, pas de matière.
- Banc studio = un seul facteur documenté sur toutes les lampes, jamais en scène, jamais compensé dans l'albédo.
- Coulures sombres fines : invisibles au rendu (0 %) même à 5,7 % dans l'albédo et assombries à 75 % ; 2 passes sans gain = changer de levier (relief / largeur), pas un 3e dosage.

## Leçons mesurées (pavé passe C, 15/11/2026)
- Une zone très sombre du concept (V < 0,2, croûte basse) n'est pas de la « rouille HSV » : en faire une CLASSE à part (albédo, rugosité, hauteur propres), sinon le profil s'inverse en bas.
- Piloter la rouille ligne par ligne sur un profil 16 bandes du concept : profil 8 bandes passé de 32/24/18/23/21/34/42/23 à 47/40/38/40/53/54/28/1 (cible 46/43/44/44/57/47/21/11).
- Chroma de rouille prise sur la moitié la plus saturée du concept (albédo 72/53/29) : SANS EFFET au rendu (rouille 91/74/55 contre 89/74/56 en B, concept 61/49/31 ; S médiane 0,34 contre 0,48). Piste non essayée : le rendu studio éclaircit/désature tout (lumi 77 contre 44), viser la chroma après rendu, pas dans l'albédo seul.
- Coulures larges floutées (sigma 140 x 3 px) : 0,29 % au rendu contre 6,24 % (3e passe sans gain). Hypothèse non mesurée : la coulure du concept est un contraste de VALEUR (plus sombre que la rouille), pas une largeur.
- Feston (1-|sin|)^p : pointes fines vers le haut, bande basse rendue trop claire (Y bas 15 % / Y médian : 0,70 contre 0,35 au concept). Hypothèse : dessiner des lobes arrondis de peinture qui pendent sur une croûte pleine et plus sombre.
- Scène à clé #D9E58A : rouille 0 % HSV à toute puissance ; mesuré sur les pixels chauds à 340 W : H 56,5° (hors 10-40°), S 0,44, V 0,196 -> la TEINTE de la lampe sort la rouille de la fenêtre (porte 2, pas l'albédo). Facteur de clé mesuré : 45 W -> lumi 21,9 ; 191 W -> 36,2 ; 340 W -> 46,4 (exposant ~0,35 ; vue Standard + remplissage).

## Leçons mesurées (passes D-E, 15-16/11/2026)

- Le SPÉCULAIRE est la cause du contraste perdu : un Principled au Specular IOR Level 0,5 ajoute un voile blanc qui éclaircit et désature la croûte et la rouille (c'est le « lumi 77 contre 44 » de la passe C). Specular IOR Level à 0 EN DUR sur les tôles peintes/rouillées (passe D) rend le contraste de valeur sans toucher l'albédo. À vérifier en premier, avant toute retouche d'albédo.
- La TEINTE de la lampe donne la teinte de la rouille : sous clé jaune-verte (#D9E58A, ou E6E2A0 en scène), la rouille sort de la fenêtre HSV 10-40°. Lumière BLANCHE pour juger la matière (passe E) ; une lampe de scène colorée se règle en porte 2, jamais en saturant l'albédo.
- Passe E (masque unique, lobes, vrai déplacement de 4 mm) : la peinture rendue 68/62/48 contre 77/71/56 au concept, et la rouille HSV 26 % contre 39 %. Correction m35 par un facteur linéaire par canal (cible/rendu)^2,2 sur la peinture seule, et par une saturation ×1,10 de la rouille (×1,25 la brûle : bleu écrasé, sRGB 80/50/1). Hypothèse : le facteur reste valable tant que lumière et vue ne changent pas ; à remesurer après chaque changement de porte 2.
- Lobes « en tente » : il faut que la peinture descende plus bas entre les lobes (profondeur 0,75-0,95, `t**0,3`, pas jointif 0,82-0,95 × largeur), avec un bord moins flou (10 px au lieu de 30). Carte à plat : profil sombre 8 bandes 29/15/9/14/12/34/73/91 contre 31/18/12/17/18/41/75/90 au concept. Hypothèse : le rendu creuse encore les bandes 4-5.
- Le milieu trop propre se règle par un voile brun gaussien (bandes 4-6, 26 %) et des taches de croûte, sans monter le bruit global.

- Asset isolé (16/11) : couleurs réglées sous la lumière neutre du studio ne se transfèrent pas au plan 1 ; règles vieillissement, verre, LCD : `blender-methode-fidelite/references/pipeline-asset-isole.md`.
