"""Damier de diagnostic (porte placement des textures). bpy, a lancer dans Blender.
Remplace le(s) materiau(x) d'objets par un damier DANS LA MEME source de coordonnees que la vraie matiere :
  source "UV"     -> TexCoord UV + Mapping (echelle u, v)  : pieces en cartes UV (tole, corps, fond)
  source "Object" -> TexCoord Object, echelle unique       : pieces en bruit/mapping Objet (sertis, tubes)
Usage : sys.dont_write_bytecode = True ; sys.path.insert(0, <dossier scripts>) ; import damier_uv
        damier_uv.damier({corps: ("UV", (24, 18)), serti: ("Object", (200,))})
Puis rendre avec LA MEME camera que la mesure, crops natifs de toutes les zones (bord droit, parois cachees).
"""
import bpy


def damier(plan, rugosite=0.8):
    """plan = {objet: (source, echelle)} ; source 'UV' (echelle=(u, v)) ou 'Object' (echelle=(s,))."""
    for o, (src, sc) in plan.items():
        m = bpy.data.materials.new("damier_" + o.name)
        m.use_nodes = True
        N, L = m.node_tree.nodes, m.node_tree.links
        b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
        b.inputs["Roughness"].default_value = rugosite
        tc, ck = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeTexChecker")
        ck.inputs["Color1"].default_value = (0.8, 0.8, 0.8, 1)
        ck.inputs["Color2"].default_value = (0.05, 0.05, 0.05, 1)
        if src == "UV":
            mp = N.new("ShaderNodeMapping")
            mp.inputs["Scale"].default_value = (sc[0], sc[1], 1.0)
            ck.inputs["Scale"].default_value = 1.0
            L.new(tc.outputs["UV"], mp.inputs["Vector"])
            L.new(mp.outputs["Vector"], ck.inputs["Vector"])
        else:
            ck.inputs["Scale"].default_value = sc[0]
            L.new(tc.outputs["Object"], ck.inputs["Vector"])
        L.new(ck.outputs["Color"], b.inputs["Base Color"])
        o.data.materials.clear()
        o.data.materials.append(m)
