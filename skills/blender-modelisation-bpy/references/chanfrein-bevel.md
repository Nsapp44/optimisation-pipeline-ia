# Chanfrein / bevel sur les arêtes

Quand le lire : en modélisant tout volume dur (machine, caisse, tôle, meuble) ou quand les reflets d'un objet paraissent plats.

## Règle (25/11/2026)
Toujours un petit chanfrein/bevel sur les arêtes : une arête vive ne capte aucun reflet, un petit biseau accroche la lumière et donne l'aspect réel.

## Application
- Modificateur Bevel : largeur petite (de l'ordre du mm à 1-2 cm à l'échelle réelle de l'objet), 1-2 segments, `limit_method='ANGLE'`, avec normales pondérées / lissage automatique pour éviter les facettes.
- Les briques de `scripts/details_bpy.py` (`biseau` et autres) servent d'abord ; sinon `bpy.ops.object.modifier_add(type='BEVEL')`.
- Vérifier au crop gros plan lumière rasante : un liseré clair doit courir sur les arêtes. Le réglage de lumière reste dans `blender-lumiere-fidelite` / `blender-analyse-lumieres`.
