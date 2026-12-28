# Géométrie, mesure et rendus (portes 0 et 1)

Déplacé tel quel du SKILL.md (scission du 14/11/2026).

## Porte 0 : tout en main avant de construire
- Le concept en taille native dans `ref/`, jamais redimensionné.
- `ref/concept_elements.json` : 12 à 15 éléments (nom, boîte x, y, l, h en % de l'image), choisis parmi ce que l'œil voit d'abord. Vérifier en dessinant les boîtes sur le concept et en regardant.
- `ref/cotes.json` : dimensions réelles en mètres écrites par nous (skill `blender-planches-reference`, §3). Jamais de cote lue sur une image générée.
- Planches des objets importants et plan de dessus (même skill).
- Assets : chercher d'abord un modèle CC0 (Poly Haven), noter la licence ; ne modéliser que ce qui manque.
- Écrire la liste « élément → asset importé / à modéliser / kit » avant le premier volume.

## Porte 1 : white box + caméra
1. Caler la caméra EN PREMIER (focale, position, visée) sur 3 ou 4 grands repères du concept : lignes sol/mur, fuyantes, bords d'ouvertures. Rien ne se place finement avant. Tout objet placé depuis une ancienne caméra est à revérifier.
2. White box : volumes gris nommés comme dans `concept_elements.json`, aux cotes de `cotes.json`.
3. Tableau de référence AVANT toute correction : par élément, décalage x/y, rapport de taille, IoU contre la boîte du concept. Sans ce tableau, aucun progrès n'est prouvable.
4. Une passe = les 3 pires éléments, géométrie et placement seulement. On ne touche ni lumière ni matières.
5. Cible : IoU ≥ 0,85 par élément, puis on remplace les volumes par les vrais objets et on remesure.

## Pièges de mesure (déjà payés)
- Mesurer la scène construite avec ses surcharges (script de construction), jamais un `.blend` enregistré plus tôt.
- Mesurer la partie visible d'un objet, pas la boîte d'un corps caché par un autre.
- Vérifier le tableau lui-même une fois : boîtes du concept en vert et boîtes de la scène en rouge dessinées sur l'image, regardées.
- Mesurer à l'image clé de chaque plan, pas seulement à la première.
- Ne jamais changer une boîte du concept pendant une passe sans refaire le tableau de départ avec la nouvelle boîte : sinon le gain affiché mélange la correction de la scène et celle de la référence.

## Leçons de passe
- Un objet déplacé pour UN plan : clés d'image limitées à ce plan (ancienne place rétablie à la 1re image du plan suivant), puis contrôle de tous les plans.
- Les lumières liées à un objet (halo de néon, reflet, appoint) le suivent quand il bouge ; si la passe est en porte 1, les lister « à déplacer en porte 2 », ne pas les oublier.
- Un objet déplacé peut se retrouver caché par un autre (néon derrière un montant) : le reconstruire à la bonne taille plutôt que le décaler, et regarder le crop.

## Conduite des rendus
- Une seule instance Blender à la fois sur la machine ; vérifier `Get-Process blender` avant de lancer.
- Mesurer le bruit (2 rendus identiques comparés) avant de choisir les samples ; les contrôles se font en basse résolution et peu de samples.
- Rendus longs par lot `.ps1` en arrière-plan, un réveil à la fin.
