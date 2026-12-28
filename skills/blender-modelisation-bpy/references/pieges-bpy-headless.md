# Pièges bpy headless (Blender 5.0) et commandes de mesure

Quand la lire : avant d'écrire un script bpy de géométrie, de caméra ou de mesure. [V] = vu dans une source ou utilisé chez nous. [NV] = non vérifié en headless 5.0.1.

## Lancer Blender
- Blender hors PATH : `"C:\Program Files\Blender Foundation\Blender 5.0\blender.exe"`. Une seule instance (`Get-Process blender`). [V]
- Toujours `-b --factory-startup -P script.py -- args` : un `.blend` enregistré plus tôt peut porter d'anciennes surcharges ; mesurer la scène reconstruite, pas `assemble.blend` seul. [V]

## Mesure
- Scripts de mesure non fournis dans ce dépôt.
- Construire puis mesurer la boîte de chaque élément (vert = concept, rouge = scène). [V]
- Projection de la boîte : `bpy_extras.object_utils.world_to_camera_view` à l'image clé du plan. [V]
- Avant tout nouveau script : `ls` du dossier du projet. [V]
- Un écart sonde / mesure inexpliqué (0,84 contre 0,78) : le noter, ne pas le lisser. [V]

## Pièges bpy 5.0
- `material.use_nodes` retiré ; Point Density retiré ; motif du Voronoi changé. [V]
- Node Wrangler échoue en headless (poll) : câbler les nœuds en bpy. [V]
- `bpy.ops.uv.smart_project` exige un objet réellement actif et en mode édition. [V partiel, dépôt MIT MartinRapcan]
- Opérateurs `bpy.ops.*` : préférer bmesh / data API ; sinon contexte explicite (`temp_override`). [NV]
- Mettre à jour la vue avant lecture : `bpy.context.view_layer.update()` avant de lire `matrix_world` après un déplacement. [NV, convention bpy]
- Mesh partagé entre objets : une surcharge de taille d'un objet doit passer par l'objet (scale), pas par les données. [NV]

## Rendus de contrôle
- Basse résolution, peu de samples : `blender -b --factory-startup -P assemble.py -- --controle --only 1,2,3 --res 960x540 --samples 96`. [V]
- Mesurer le bruit (2 rendus identiques) avant de choisir les samples ; rendus longs par lot `.ps1` en arrière-plan. [V]
