# Matières : liste de contrôle (porte 3, textures, relief)

[V] = vu dans une source. [NV] = non vérifié : à tester en headless 5.0.1 avant de s'y fier.

## Porte 3 : matières et saleté (repris du SKILL.md)
- Élément par élément, crop natif du concept à côté du crop du rendu, même cadrage.
- Couleurs mesurées à points fixes sur les deux images.
- La saleté va où elle se forme : coins, bas des murs, creux, coulures vers le bas.

## Modéliser ou faux relief ?
- Relief qui change la silhouette, ou vu de profil / de près : MODÉLISER.
- Relief fin vu de face (joints, grain, rivets, grilles, lettrage en creux, peinture écaillée) : normal / bump.
- Gros relief sur grande surface visible (sol, mur) : displacement.
- Détail trop long à modéliser et vu de loin ou de face : texture « faussement 3D » (image peinte + normal tirée de l'image). Outil : DeepBump en ligne de commande (GPL-3.0); noter la commande exacte dans le SUIVI du chantier.
- Parallax : inutile en Cycles. [NV]

## Règles de matière
1. Cartes : Base Color (sRGB), Roughness et Normal (Non-Color) toujours ; Metallic seulement sur les métaux ; Height seulement si vrai relief. [NV, convention]
2. `image.colorspace_settings.name = "Non-Color"` pour tout sauf la couleur. [V]
3. Normal : Image Texture -> `ShaderNodeNormalMap` -> entrée Normal du Principled, jamais l'image en direct. [V]
4. Blender attend une normale OpenGL (ambientCG : fichier « NormalGL » [NV]) ; sinon inverser le vert. [V]
5. Height -> `ShaderNodeDisplacement` (Scale en mètres) -> sortie Displacement. Midlevel 0,5 en 8 bits. [V]
6. `material.displacement_method` (depuis 4.1, plus sous `material.cycles`) : BUMP (défaut), DISPLACEMENT, BOTH. [V]
7. Vrai displacement seulement sur les grandes surfaces visibles ; subdivision adaptative non expérimentale en 5.0 (propriétés bpy NV). [V]
8. Carte AO : ne pas la multiplier sur la couleur en Cycles (déjà calculée) ; au plus, salir les creux. [NV]
9. Échelle en mètres réels : Mapping Scale = 1 / taille réelle (ambientCG donne `dimensionsData`). [V partiel]
10. Répétition visible : projection Box (`tex.projection = "BOX"`, `projection_blend` : [NV]) + coordonnées Object ; dé-tuilage stochastique. [V]
11. Roughness JAMAIS uniforme (cause n°1 du rendu fade) : bruit faible contraste (environ plus ou moins 25 %) + carte de saleté contrastée. [V]
12. Crasse des creux : creux + (1 - AO). [V]
13. Arêtes : nœud Bevel 0,5-2 cm sur Normal (jusqu'à ~20 % de temps en plus) ou modificateur Bevel. [V]
14. Usure des bords : Bevel contre Geometry Normal (convexité) + bruit -> masque peinture écaillée / métal nu / rouille. Repères : 0,2-0,4 usé, 0,7 et plus abandonné. Pointiness et nœud AO : [NV]
15. Roughness plancher 0,01-0,05 ; metallic 0 ou 1 (repères RobLe3). [V]

## Sources de textures
- API Poly Haven (`api.polyhaven.com`) : assets CC0 ; User-Agent unique et générique exigé, scraping interdit. Oui. [V]
- ambientCG, API `/api/v2/full_json` : CC0, usage commercial permis ; type Decal à tester.
- Un script `requests` avec User-Agent générique suffit, sans addon.
- Nœuds natifs : Bevel + AO + Noise/Voronoi pour bords usés, crasse, coulures.
- Rien de prêt trouvé pour le verre sale et les coulures : à faire en nœuds.
- NE PAS copier : Slap It! (aucune licence), ninofiliu/blender-ambientcg-addon (GPL). Node Wrangler échoue en headless : câbler en bpy.

## Changements Blender 5.0
- `use_nodes` des matières retiré.
- Motif du Voronoi changé.
- Point Density retiré.

## Contrôle automatique par matière
Script non fourni dans ce dépôt (voir le skill `blender-textures-relief`, references/controle-matieres.md). À vérifier :
- roughness non constante ;
- Normal Map ou Bump présent ;
- images de données en Non-Color ;
- aucune texture manquante.
