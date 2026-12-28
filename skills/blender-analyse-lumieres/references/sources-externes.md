# Sources externes : méthodes d'éclairage, calibration, mesure

**Quand la lire** : avant de fixer une méthode d'inventaire, de placement ou de mesure, quand un réglage ne converge pas, ou quand un tube néon blanchit au rendu. Idées reformulées seulement (aucun texte copié) ; la licence dit ce qu'on aurait le droit de reprendre.

**Priorité** : les règles dures du SKILL.md l'emportent. Une idée d'ici ne s'applique que si elle ne les contredit pas ; les puces marquées (limite) ne justifient jamais une light absente du concept (règles 2 et 8).

## Lire l'image de référence (inventaire)
- Ombres = direction de la source ; bord d'ombre net = source petite, doux = source grande ; chute rapide de la lumière = source proche ; la forme des reflets = la forme de la source. Compter tout ce qui émet. Un concept art n'obéit pas à la physique : ne pas chercher une source pour chaque incohérence. [5]
- Ordres de grandeur (vus en extrait seulement, à confirmer) : écran LCD ~250 cd/m², tube fluo ~12 000, ciel nocturne ~0,001. Utile pour l'ordre relatif des sources, pas comme valeurs à saisir. [10]

## Placer
- Un rôle unique par light ; une light qui n'améliore pas l'image est retirée. Contrôle : rendu « cette light seule », puis « toutes ». [1]
- Luminaire visible (practical) : la lumière part de l'endroit de la vraie source, en objet émissif, en area light, ou les deux (limite : chez nous, l'objet émetteur d'abord, règle 8). Régler exposition et couleur, pas la décroissance. [1]
- Halo d'un luminaire : mesh émissif + petite area light cachée juste devant (limite : seulement si l'objet émetteur seul ne donne pas le halo du concept, et à l'endroit exact de la source). [7]
- Scène sombre : world presque noir (0,10-0,20), un seul fill ambiant au plus (limite : seulement s'il correspond à une source du concept, ex. extérieur par les vitres), petits émetteurs entre 800 et 3000. [2]
- Si on ne voit plus d'où vient la lumière principale, le fill est trop fort. [7]
- Cycles : MIS activé pour les area lights ; les portals ne servent que la lumière d'environnement. [6]
- Light Groups (Cycles) : régler chaque light au compositeur (vu en extrait, à confirmer). [10]

## Tube néon qui blanchit (recette)
Une émission forte donne un objet blanc à l'image : la couleur est perdue. Parade : Mix Shader de 2 Emission, facteur = Light Path « Is Camera Ray » ; une Emission donne la couleur saturée vue par la caméra, l'autre la puissance qui éclaire la scène. À appliquer directement aux tubes néon verts. [8]

## Calibrer et mesurer rendu / référence
- Ordre de calibration : cadrage, noirceur du world, matériaux, émission, exposition en dernier. Suivre p95 + moyenne. Ne jamais masquer un écart par du bloom ou une surexposition. [2]
- Désaccord : [7] dit de verrouiller l'exposition d'abord, [2] de la régler en dernier. Règle maison (skill `blender-lumiere-fidelite`) : on corrige les sources, jamais par l'exposition globale ; boucle EV dans sa référence `cinema-exposition-brume-neons.md`.
- Mesure par grille 4x4, seuil 24/255 par canal ; 7 points fixes en moyenne 5x5 ; un seul changement à la fois ; même tone mapping des deux côtés. [3]
- Comparer les sRGB à points fixes photo / rendu ; aperçu 500 px et 64 samples pendant le réglage, final ensuite. [4]
- Sol mouillé : diffus plus sombre + plus brillant, eau dans les creux (chiffres de seconde main, non vérifiés). [9]

## Lacune
Aucune source ne donne de tolérance de luminance par zone. Notre contrôle (médiane rendu / référence, cible 0,8-1,25, grille + seuil) reste une règle maison : la garder, ne pas la présenter comme une norme.

## Sources et licences
| N° | Source | Licence |
|---|---|---|
| 1 | https://chrisbrejon.com/cg-cinematography/chapter-5-master-lighting/ et `chapter-4-light-categories/` | aucune : idées seulement |
| 2 | https://github.com/RobLe3/cc-blender-skill (blender-lighting, reference-look-calibration) | MIT |
| 3 | https://paprika3d.com/docs/guides/threejs-looks-different-from-blender | non indiquée : idées seulement |
| 4 | https://github.com/butchorpeza/3d-blender-scene-from-reference | MIT |
| 5 | https://strobist.blogspot.com/2006/04/reverse-engineering-other-shooters.html | blog, aucune |
| 6 | https://docs.blender.org/manual/en/latest/render/cycles/light_settings.html | CC-BY-SA 4.0 |
| 7 | https://www.pixelsanctuary.com/tutorials/cinematic-lighting-blender | droits réservés |
| 8 | https://blenderartists.org/t/why-am-i-losing-the-colour-of-my-emission-objects-when-in-cycles/1407201 | forum, licence non indiquée |
| 9 | https://www.fxguide.com/fxfeatured/game-environments-partc/ | article, licence non indiquée |
| 10 | Extraits non relus en entier (Light Groups, luminances) | à confirmer |
