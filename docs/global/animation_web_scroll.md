# Skill (BROUILLON, non installé) : animation 3D cinématique au scroll, depuis un seul prompt

But : repartir d'une conversation vide, un prompt, et obtenir le résultat en 1 à 3 passes automatiques (10 max), sans conversation de deux jours.

## Prompt type (ce que l'utilisateur colle)
« Scène cinématique au scroll : [objet], flottant sur fond de page, page HTML autonome, texte en colonne à gauche, matériaux réalistes CC0, références photo GPT. »

## Entrées à fixer AVANT le premier rendu (questions en UN pop-up, sinon défauts ci-dessous)
- Objet + dimensions réelles (m). Défaut : à mesurer dans le fichier source.
- Matériaux : textures CC0 (Poly Haven / ambientCG), jamais de couleur unie pour le bois. Défaut : chêne Wood049, bois foncé = même texture teintée sombre (tint ~0,30/0,15/0,09), grain fort (normal 1,1, échelle 3), laiton = métal 1,0 rugosité 0,3.
- Photo de référence GPT (ambiance, jamais vérité géométrique) ; si l'utilisateur envoie une capture de référence, la lire D'ABORD (demander son enregistrement dans le dossier d'essai dès le départ).
- Pièces/éléments : épaisseur réelle, jeu réel, pas de marques de coupe dessinées.

## Pipeline (ordre fixe, une porte par étape)
1. Pavage 2D (contours, aires, 0 recouvrement) → 2. scène Blender paramétrée en tête de fichier (matériaux, lumières, caméras par marqueurs) → 3. test 7 images basse rés. + planche → 4. portes V1-V8 (existence, cadrage ≥3 %, stabilité, exposition 0,35-0,62, netteté hors flou DOF, pièces visibles, pas de chute d'alpha, continuité du fond) → 5. rendu complet (Cycles, OIDN, AgX, ~3,4 s/image 1600×900) → 6. post (fond #faf6f0, saturation +12 %, vignette 7 %, grain 1,2 %) → 7. WebP 1280/640 + final.webp → 8. page GSAP ScrollTrigger scrub canvas.
Règles de page : texte en colonne gauche 34 % (≥900 px), image à droite avec masque radial `closest-side 82 %`, mobile = image en haut / texte en bas, dpr ≤ 2, `svh`, image chargée la plus proche, reduced-motion = final.webp, serveur de test port libre (8791).

## Pièges déjà rencontrés (à ne plus payer)
- PowerShell : `Start-Process -PassThru` rend ExitCode vide → tester `-not $p.ExitCode`.
- Panneau navigateur < 900 px de large = mise en page mobile : redimensionner à 1440×900 pour vérifier le bureau.
- Port 8765 pris par une autre session.
- Masque trop serré ou `farthest-corner` : bord rectangulaire visible ou gros plans rongés.
- Calibrage des portes : V2 ne doit pas compter l'ombre du sol, V5 ne doit pas compter le flou de profondeur de champ volontaire, V8 se mesure sur le post.
- Luminance cible ~0,55 (rendu un peu clair à 0,60-0,64).
- Ne pas chercher une maquette dans des dossiers de clients privés : appliquer le principe décrit.

## Boucle de passes automatiques
Passe n : rendu test → portes → lire la planche (une seule fois) → corriger seulement les portes rouges et les écarts à la référence → rendu complet. Arrêt à portes vertes + planche conforme à la référence ; 10 passes max ; coût relevé par `get_usage` à chaque passe.

## Coût mesuré
À viser : 1 conception (architecte) + 1 executant scène + 1 testeur par passe.

## Leçons passe 2-3
- **Fond exact** : le fond rendu doit valoir exactement la couleur de page (#faf6f0) ; appliquer le post (saturation, vignette) sur l'OBJET seulement (masque alpha), sinon rectangle visible. Seul un masque radial ne suffit pas.
- **Fondu des bords dans le canvas** en plus du masque CSS (ici 12 % côtés, 14 % haut, 6 % bas) ; vérifier en gros plan (45 %), à 65 %, en haut de page et en mobile 375.
- **Objets réels : photos mesurées d'abord**, jamais inventés (cotes, pince) ; l'utilisateur voit tout de suite la différence. Demander l'enregistrement des captures de référence dans le dossier d'essai dès le départ.
- **Cache navigateur** : frames de même nom = anciennes images affichées ; versionner l'URL (`?v=r3`).
- **diff_seq** : lancer sur les PNG bruts `raw_*` (pas sur le dossier post, qui contient des WebP).
- **Porte G8 (continuité)** : diff pixel entre images consécutives croît avec le zoom (plus de détail par pixel) : normaliser par la vitesse caméra ou seuil par phase  ; ne pas assouplir le seuil global sans justification.
- **Portes à ne pas oublier** : « ressemblance à la photo de référence » et « bord de l'image vs fond de page » (le cadre ne les attrapait pas ; c'est l'utilisateur qui les a vues).
- **Mobile** : vérifié à 375×812 : aucun débordement horizontal (scrollWidth = 375), image centrée fondue, texte lisible ; remettre le panneau en `desktop` après test.

## Leçon 08/11 : pas de fondu entre images
Un fondu (alpha) entre deux images à fort mouvement donne un effet « lunettes 3D » dès qu'on s'arrête entre deux images. Ne jamais mélanger. À la place : images intermédiaires par flux optique (OpenCV Farneback) dans les zones à fort écart (> ~15/image) ; affichage de l'image la plus proche, jamais de calage « triché ». Zones d'éclatement (pièces qui volent, mouvement trop grand) : le flux échoue (dédoublement), garder les images entières ou re-rendre dans Blender avec plus d'images. Ralentir aussi le scroll dans les zones rapides (remap non linéaire).

## Leçon 08/11 (suite) : le scroll lent et l'arrêt (utilisateur qui scrolle TRÈS doucement)
- **Tester au rythme du vrai utilisateur** : il scrolle lentement et reste longtemps sur chaque image. Un défaut invisible en scroll rapide (images intermédiaires plus douces) saute aux yeux à vitesse lente.
- **Netteté des images calculées** : l'interpolation adoucit (Laplacien ~60 % de l'original). Re-netteifier chaque image (masque flou, réglé pour retrouver la variance du Laplacien des deux sources).
- **Le lissage de scroll (`scrub` GSAP) ne doit pas traîner** : `scrub:0.6` = glissade de 0,6 s à l'arrêt, « ding ding ding » à travers les images. Mettre ~0,2.
- **Ne pas coller au scroll (« tricher »)** : l'affichage rattrape une CIBLE = prochaine vraie image (entière ou intermédiaire) dans le sens du scroll, à vitesse rapide avec un minimum (ratio 0,35, mini 0,05 image/frame), même si le scroll est lent. Ainsi on n'est jamais entre deux images et l'arrêt est net sur une vraie image.
- **Toujours incrémenter la version de cache** (`?v=rN`) à chaque changement d'images ou de logique.
- **Zone morte sur le sens** : ne changer de sens (ceil → floor de la cible) que si le scroll recule de > 0,1 image, sinon un recul d'un pixel ramène l'affichage d'une image entière.
- **Vérifier par trace, pas à l'œil** : mettre `window.__tr` (push dans `draw()`), piloter `scrollBy` lentement puis vite via javascript_tool, compter les images affichées APRÈS le dernier scroll (mesuré 08/11 : 0 en scroll lent, ~8 en 100 ms en scroll très rapide = vidage du retard) et les retours en arrière (0). Le volet navigateur est bridé en cadence (~20 i/s) : ça ne juge pas la fluidité ressentie.
- **Pièces qui bougent = pas d'interpolation** (08/11, constaté à scroll lent) : le flux optique dédouble tout petit objet qui se déplace beaucoup, même en zoom caméra. Mesure du désaccord entre les deux images déformées (p99 de |wa−wb|, > ~140) = signal de dédoublement ; contrôle visuel par planche contact des h_*.webp. Zones sûres = zoom caméra pur ; zone avec pièces en vol = images entières seulement (ou re-rendu Blender plus dense).

## Leçons 08/11 (nuit)
- **Objets en mouvement rapide (pièces qui volent) : jamais de flux optique** (il les dédouble : « lunettes 3D »). Faire de VRAIS rendus intermédiaires : `sc.frame_set(n, subframe=0.5)` en Blender (option `--half --frames a,b,c`, ~5 s/image à 1600x900), même post, export WebP, puis ajouter la zone aux demi-images. Le flux optique reste bon pour un zoom caméra pur.
- Mesure du risque de doublon avant de rendre : p99 de |wa−wb| (flux avant/arrière) > ~140 = doublon probable.
- Halo autour du canvas : les bords du rendu sont sombres (vignette cuite) ; le masque radial les laisse semi-visibles. Élargir les fondus vers la couleur du fond (≈17 % côtés, 20 % haut, 14 % bas) plutôt que toucher au masque.
- Premier bloc de texte : visible dès la 1re image (pas de fondu d'entrée), sinon le visiteur voit le visuel seul.
- Limite : le navigateur de test est bridé (~20 fps), il ne juge pas la fluidité ressentie  ; l'utilisateur teste à la main, lentement.

## Leçons 08/11 (soir)
- **Fondu de bord : le dessiner DANS le canvas, calé sur l'image** (`globalCompositeOperation='destination-in'` + dégradé radial mis à l'échelle w/2,h/2 sur le rect de l'image). Jamais de masque CSS sur la boîte du canvas (≠ rect de l'image en `contain` → pièces coupées net en haut/bas) ni de dégradés linéaires en plus (double fondu = auras). Vignette du post à 0 : fond de l'image = fond de page.
- **Cache navigateur** : toute reconstruction des images ⇒ nouveau `?v=rNN`, sinon les anciennes et nouvelles images se mélangent (« tout est dédoublé »).
- Les compteurs de fichiers ne prouvent pas l'avancement d'un rendu (anciens fichiers) : lire le log (`Blender quit`).
