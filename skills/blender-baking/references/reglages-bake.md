# Cuisson Blender : quand, quoi, réglages

Quand la lire : avant de lancer un bake. [V] = vu dans une source (recherche du 14/11/2026). [NV] = non vérifié, jamais testé en headless 5.0.1 chez nous. Rien ci-dessous n'a été exécuté chez nous.

## Quand cuire
| Besoin | Cuire ? |
|---|---|
| Rendu Cycles final (image / vidéo) | Non : la lumière est recalculée. [V] |
| Export web / temps réel (glTF) | Oui, lightmap sur une 2e UV. [V] |
| AO précalculée (salir les creux, usage temps réel) | Oui. [V] |
| Figer des cartes procédurales en images (allègement, export) | Oui, type DIFFUSE ou EMIT selon la carte [NV] |
| Normales d'un modèle détaillé vers un modèle léger | Oui, sélectionné vers actif [NV] |

## Réglages Cycles de bake
- Moteur Cycles ; `bpy.ops.object.bake(type='COMBINED'|'DIFFUSE', pass_filter=...)` ; marge 16 px ; à refaire à chaque changement de lumière. [V]
- Autres types de bake (`AO`, `NORMAL`, `ROUGHNESS`, `EMIT`) : disponibles dans `bpy.ops.object.bake`. [NV]
- Haute -> basse définition : `scene.render.bake.use_selected_to_active = True`, haute en sélection, basse active, `cage_extrusion` et `max_ray_distance` réglés selon l'écart des surfaces ; `normal_space = 'TANGENT'`. [NV]
- `scene.render.bake.margin = 16`, `margin_type` : [NV].
- Samples de bake modestes d'abord ; mesurer le bruit sur deux cuissons identiques avant de monter. [NV, même méthode que les rendus]
- Image cible : créer l'image (`bpy.data.images.new`), l'ajouter dans la matière comme nœud Image Texture ACTIF et sélectionné ; image de données en `Non-Color`. [NV]
- Enregistrer l'image cuite (`image.save_render` ou `filepath_raw` + `save()`), puis la réimporter en matière si besoin. [NV]

## Contrôle
Regarder la carte cuite ET l'objet qui la porte, à côté du rendu non cuit ; chercher coutures UV, noir aux bords (marge) et ombres inversées. « Fait » = carte + crop. Ne pas livrer un bake non regardé.
