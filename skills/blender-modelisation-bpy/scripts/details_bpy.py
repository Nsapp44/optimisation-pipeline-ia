"""details_bpy.py (22/11/2026) : briques de geometrie + petits details valides d'une machine rouillee,
reutilisables par un autre asset DES la passe geometrie (porte 1). Copie + parametrage de la source validee, rien de nouveau.

Import : sys.path.insert(0, r"~/.claude/skills/blender-modelisation-bpy/scripts"); import details_bpy as db

REPERE (une seule convention, partout) :
  plan de pose = plan XY LOCAL, +Z local = normale qui SORT de la tole (vers le regard). Un detail en saillie a z > 0,
  ce qui rentre dans la machine (tambour) a z < 0. `repere(origine, normale, haut)` rend la Matrix local -> monde
  (X local = haut x normale, Y local = haut projete). Les fonctions a (centre, axe) appellent repere(centre, axe, haut).
  Les objets sont construits en coordonnees LOCALES et poses par `obj.matrix_world = matrice` (maillage NON cuit) :
  les coordonnees Objet d'une matiere suivent donc le detail (u = X local, v = Y local, z = saillie).
  Exceptions (maillage en coordonnees MONDE, matrix_world = identite) : rivets_points, faces_cachees.
  Profils de revolution (tour) : [(rayon, z)] autour de Z local. Source en « dx < 0 = vers la camera » : z = -dx.

DETAIL -> FONCTION
  tole prete pour le vrai deplacement (grille dense pas 1,2-4 mm, UV 0..1, trou rond)   -> panneau_dense
  habillage des faces non vues (dessus, dos, flanc loin, dessous)                         -> faces_cachees
  anneau de hublot tourne + vitre bombee                                                  -> hublot
  joint caoutchouc : interieur epais qui MORD sur la vitre + exterieur au pied de l'anneau  -> joint_hublot
  rivets domes (r 4,6 mm) repartis sur un cercle, fusionnes en un objet, zone exclue        -> rivets_cercle
  rivets / goujons a des points donnes                                                    -> rivets_points
  tambour tourne + ailettes trapezes (base 34, sommet 20, hauteur 26 mm) + moyeu           -> tambour
  charniere : plaque epaisse + pions arrondis (Bevel 10 mm 5 seg + WeightedNormal) + goujons -> charniere
  tiroir : facade biseautee en saillie + gorge sombre rapportee + fente + levre   -> tiroir
  plaque rivetee : boite biseautee, 4 rivets, face arriere DANS la tole                     -> plaque_rivetee
  variantes : hublot(profil='plat', largeur_plate, gradins, h_gradin) ; charniere(pions=False) ; ouvrir_face_avant(caisson)
  cote de la face plate de l'anneau (pour poser les rivets)                              -> face_anneau
  briques : mesh_obj, boite, tour, cyl, rrect, prisme, anneau, biseau, subsurf, lisser_normales, fusion, prendre, remplir, repere

REGLE : un detail pose sur une tole deplacee (vrai deplacement +-2 mm) s'ENFONCE de 2 mm dedans (argument `enfonce`,
  defaut 0.002) : sa face arriere est a z = -0.002, jamais a z = 0, sinon il flotte dans les creux du deplacement.

Matieres : chaque fonction prend mat=None ; None = un gris neutre partage (« details_gris »). Aucune matiere elaboree ici
  (voir matieres_usure.py). Plusieurs matieres sur un objet fusionne = indices de matiere (0, 1) documentes par fonction.
Tout en metres. Les cotes de la machine source ne sont que des valeurs par defaut des PETITES pieces.
"""
import bpy, bmesh
import numpy as np
from math import pi, cos, sin, asin, sqrt, radians
from mathutils import Vector, Matrix

PREFIXE_MOD = "det"          # noms des modificateurs : det_sub, det_bev, det_wn


# ------------------------------------------------------------------ repere, matiere neutre
def repere(origine, normale=(0, 0, 1), haut=(0, 0, 1)):
    """Matrix local -> monde : origine, Z local = normale (sort de la tole), Y local = haut projete, X = Y x Z."""
    z = Vector(normale).normalized(); h = Vector(haut)
    if abs(h.normalized().dot(z)) > 0.999: h = Vector((0, 1, 0)) if abs(z.y) < 0.9 else Vector((1, 0, 0))
    y = (h - h.dot(z) * z).normalized(); x = y.cross(z)
    M = Matrix.Identity(4)
    for i in range(3): M[i][0], M[i][1], M[i][2], M[i][3] = x[i], y[i], z[i], origine[i]
    return M


def _M(m): return Matrix.Identity(4) if m is None else Matrix(m)


def gris_neutre():
    """Gris neutre partage (0,5, rugosite 0,6) ; marche que use_nodes existe ou non (Blender 5)."""
    m = bpy.data.materials.get("details_gris")
    if m: return m
    m = bpy.data.materials.new("details_gris"); m.diffuse_color = (0.5, 0.5, 0.5, 1.0); m.roughness = 0.6
    try: m.use_nodes = True
    except Exception: pass
    nt = getattr(m, "node_tree", None)
    if nt:
        b = nt.nodes.get("Principled BSDF")
        if b: b.inputs["Base Color"].default_value = (0.5, 0.5, 0.5, 1.0); b.inputs["Roughness"].default_value = 0.6
    return m


def _mat(o, *mats):
    for m in mats: o.data.materials.append(m if m is not None else gris_neutre())
    return o


def _xf(co, M):
    return [tuple(M @ Vector(c)) for c in co]


# ------------------------------------------------------------------ briques
def mesh_obj(nom, co, faces, uv=None, coll=None, mat=None, matrice=None, lisse=False):
    """Objet depuis sommets / faces (coords locales), uv = tableau (nb sommets, 2) optionnel, pose par matrice."""
    me = bpy.data.meshes.new(nom); me.from_pydata([tuple(map(float, c)) for c in co], [], [tuple(map(int, f)) for f in faces])
    if uv is not None and len(faces):
        lay = me.uv_layers.new(name="UVMap"); idx = [v for f in faces for v in f]
        lay.data.foreach_set("uv", np.asarray(uv, np.float32)[idx].ravel())
    if lisse:
        for p in me.polygons: p.use_smooth = True
    me.update(); o = bpy.data.objects.new(nom, me); (coll or bpy.context.scene.collection).objects.link(o)
    o.matrix_world = _M(matrice)
    if mat is not False: _mat(o, mat)
    return o


def _geo_boite(u0, u1, v0, v1, z0, z1):
    co = [(x, y, z) for x in (u0, u1) for y in (v0, v1) for z in (z0, z1)]
    return co, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


def _geo_tour(prof, segs):
    co, f = [], []; n = len(prof)
    for k in range(segs):
        a = 2 * pi * k / segs
        for r, z in prof: co.append((r * cos(a), r * sin(a), z))
    for k in range(segs):
        k2 = (k + 1) % segs
        for m in range(n - 1): f.append((k * n + m, k * n + m + 1, k2 * n + m + 1, k2 * n + m))
    return co, f


def _geo_dome(r, h, enfonce=0.0015, segs=20):
    """Dome de rivet (profil du cas d'origine) : sommet z = h, pied z = -enfonce (sous la face d'appui)."""
    return _geo_tour([(0.0, h), (0.50 * r, 0.92 * h), (0.80 * r, 0.65 * h), (0.98 * r, 0.22 * h), (r, -enfonce), (0.0, -enfonce)], segs)


def boite(nom, u0, u1, v0, v1, z0, z1, matrice=None, mat=None, coll=None):
    co, f = _geo_boite(u0, u1, v0, v1, z0, z1); return mesh_obj(nom, co, f, None, coll, mat, matrice)


def tour(nom, prof, matrice=None, segs=96, mat=None, coll=None):
    """Revolution autour de Z local ; prof = [(r, z)], z > 0 = sort de la tole. Faces lisses.
    SENS : normale = (-dz, dr) dans le plan (r, z) = la matiere est a DROITE du parcours (profil ouvert parcouru vers r
    croissant = normale +z ; profil ferme parcouru dans le sens HORAIRE en (r vers la droite, z vers le haut))."""
    co, f = _geo_tour(prof, segs); return mesh_obj(nom, co, f, None, coll, mat, matrice, lisse=True)


def cyl(nom, centre, axe, r, z0, z1, segs=32, mat=None, haut=(0, 0, 1), coll=None):
    """Cylindre plein d'axe `axe` passant par centre, de z0 a z1 le long de l'axe."""
    return tour(nom, [(0.0, z0), (r, z0), (r, z1), (0.0, z1)], repere(centre, axe, haut), segs, mat, coll)


def rrect(u0, u1, v0, v1, r, seg=6):
    """Contour (u, v) d'un rectangle arrondi (rayon r, seg segments par coin)."""
    r = min(r, (u1 - u0) / 2 - 1e-6, (v1 - v0) / 2 - 1e-6); pts = []
    for (cu, cv, a0) in ((u1 - r, v1 - r, 0), (u0 + r, v1 - r, 90), (u0 + r, v0 + r, 180), (u1 - r, v0 + r, 270)):
        for k in range(seg + 1):
            a = radians(a0 + 90 * k / seg); pts.append((cu + r * cos(a), cv + r * sin(a)))
    return pts


def lisser_normales(o, lisse=None):
    """Recalcule les normales vers l'exterieur (bmesh) ; lisse=True/False force l'ombrage lisse/plat."""
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if lisse is not None:
        for p in o.data.polygons: p.use_smooth = lisse
    o.data.update(); return o


def prisme(nom, cont, z0, z1, matrice=None, mat=None, coll=None):
    """Extrusion d'un contour convexe (u, v) entre z0 et z1."""
    n = len(cont); co = [(u, v, z1) for u, v in cont] + [(u, v, z0) for u, v in cont]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    return lisser_normales(mesh_obj(nom, co, f, None, coll, mat, matrice))


def anneau(nom, ext, inn, z0, z1, matrice=None, mat=None, coll=None):
    """Anneau monobloc : contours exterieur / interieur (meme nombre de points), epaisseur z0..z1."""
    n = len(ext)
    co = [(u, v, z1) for u, v in ext] + [(u, v, z1) for u, v in inn] + [(u, v, z0) for u, v in ext] + [(u, v, z0) for u, v in inn]
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(i, j, n + j, n + i), (2 * n + i, 3 * n + i, 3 * n + j, 2 * n + j), (i, 2 * n + i, 2 * n + j, j), (n + i, n + j, 3 * n + j, 3 * n + i)]
    return lisser_normales(mesh_obj(nom, co, f, None, coll, mat, matrice))


def subsurf(o, n):
    """Subsurf SIMPLE (ne lisse pas la forme), 0 en vue, n au rendu : densifie pour le vrai deplacement."""
    m = o.modifiers.new(PREFIXE_MOD + "_sub", "SUBSURF"); m.subdivision_type = "SIMPLE"; m.levels = 0; m.render_levels = n; return o


def biseau(o, w=0.002, segments=2):
    """Bevel par angle + WeightedNormal (volumes durs)."""
    m = o.modifiers.new(PREFIXE_MOD + "_bev", "BEVEL"); m.width = w; m.segments = segments; m.limit_method = "ANGLE"
    o.modifiers.new(PREFIXE_MOD + "_wn", "WEIGHTED_NORMAL"); return o


def prendre(o):
    """(co, faces, lisse) d'un objet temporaire (coords locales), puis suppression de l'objet et du maillage."""
    me = o.data; co = [tuple(v.co) for v in me.vertices]; f = [tuple(p.vertices) for p in me.polygons]; sm = [p.use_smooth for p in me.polygons]
    bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return co, f, sm


def remplir(o, parts, mats=None):
    """Remplace le maillage de o (nom, modificateurs, matrice gardes) par la reunion de parts = [(co, faces, lisse, indice matiere)]."""
    co, f, mi, sm = [], [], [], []
    for c, ff, s, k in parts:
        n = len(co); co += list(c); f += [tuple(v + n for v in p) for p in ff]; mi += [k] * len(ff)
        sm += [s] * len(ff) if isinstance(s, bool) else list(s)
    old = o.data; me = bpy.data.meshes.new(old.name + "_f"); me.from_pydata(co, [], f)
    for m in (list(old.materials) if mats is None else [x if x is not None else gris_neutre() for x in mats]): me.materials.append(m)
    me.polygons.foreach_set("material_index", mi); me.polygons.foreach_set("use_smooth", sm); me.update()
    o.data = me; bpy.data.meshes.remove(old); return o


def fusion(nom, parts, mats=(None,), matrice=None, coll=None):
    """Nouvel objet = reunion de parts [(co, faces, lisse, indice matiere)], matieres mats (indices 0, 1...)."""
    o = mesh_obj(nom, [], [], None, coll, False, matrice); return remplir(o, parts, list(mats))


# ------------------------------------------------------------------ tole et habillage
def panneau_dense(nom, larg, haut, pas=0.003, trou=None, mat=None, matrice=None, subdiv=2, coll=None):
    """Tole plane prete pour le VRAI deplacement : grille de pas `pas` (source : 1,2 mm sans Subsurf, ou 4 mm + Subsurf
    simple 2), coin bas-gauche en (0, 0), u = X local de 0 a larg, v = Y local de 0 a haut, normale +Z, UV 0..1 PAR panneau.
    trou = (cu, cv, r) en coords locales : faces dont le centre est dans le cercle retirees (bord crenele, a couvrir par
    un anneau de rayon > r + pas). subdiv = niveaux de rendu du Subsurf simple (0 = aucun)."""
    nu, nv = max(1, int(round(larg / pas))), max(1, int(round(haut / pas)))
    us, vs = np.linspace(0, larg, nu + 1), np.linspace(0, haut, nv + 1); U, V = np.meshgrid(us, vs)
    co = np.stack([U.ravel(), V.ravel(), np.zeros(U.size)], 1)
    j, i = np.mgrid[0:nv, 0:nu]; a = (j * (nu + 1) + i).ravel()
    f = np.stack([a, a + 1, a + nu + 2, a + nu + 1], 1)                      # sens direct en (u, v) : normale +Z
    if trou:
        if len(trou) == 2: trou = (trou[0][0], trou[0][1], trou[1])        # ((cu, cv), r) accepte aussi
        uc =(us[i.ravel()] + us[i.ravel() + 1]) / 2; vc = (vs[j.ravel()] + vs[j.ravel() + 1]) / 2
        f = f[np.hypot(uc - trou[0], vc - trou[1]) > trou[2]]
    uv = np.stack([U.ravel() / larg, V.ravel() / haut], 1)
    o = mesh_obj(nom, co, f, uv, coll, mat, matrice)
    if subdiv: subsurf(o, subdiv)
    return o


_DIRS = {"+X": (0, 1), "-X": (0, -1), "+Y": (1, 1), "-Y": (1, -1), "+Z": (2, 1), "-Z": (2, -1)}
_OPP = {"+X": "-X", "-X": "+X", "+Y": "-Y", "-Y": "+Y", "+Z": "-Z", "-Z": "+Z"}


def faces_cachees(objet_ou_bbox, faces=("dessus", "dos", "flanc"), jeu=0.002, mat=None, avant="-Y", flanc="+X", nom="faces_cachees", coll=None):
    """Plans d'habillage des faces NON vues pour que TOUTES les faces soient habillees (cas d'origine : dessus, flanc loin, dos).
    objet_ou_bbox = objet (bbox monde de ses coins) ou ((x0, y0, z0), (x1, y1, z1)). avant = direction monde de la facade
    (le dos est a l'oppose) ; flanc = direction monde du flanc non vu ; "flanc2" = flanc oppose ; "dessus" +Z, "dessous" -Z.
    Chaque plan est a `jeu` hors de la bbox (pas coplanaire), deborde de `jeu` sur les autres axes, normale vers
    l'exterieur, UV 0..1. Maillage en coords MONDE. Rend la liste des objets (nom_<face>)."""
    if isinstance(objet_ou_bbox, bpy.types.Object):
        bpy.context.view_layer.update(); pts = [objet_ou_bbox.matrix_world @ Vector(c) for c in objet_ou_bbox.bound_box]
        lo = [min(p[i] for p in pts) for i in range(3)]; hi = [max(p[i] for p in pts) for i in range(3)]
    else:
        lo, hi = list(objet_ou_bbox[0]), list(objet_ou_bbox[1])
    assert _DIRS[flanc][0] not in (_DIRS[avant][0], 2) and _DIRS[avant][0] != 2, "faces_cachees : avant et flanc horizontaux et perpendiculaires"
    dmap = {"dessus": "+Z", "dessous": "-Z", "dos": _OPP[avant], "flanc": flanc, "flanc2": _OPP[flanc]}
    obs = []
    for nomf in faces:
        ax, sg = _DIRS[dmap[nomf]]; a1, a2 = [k for k in range(3) if k != ax]
        val = (hi[ax] + jeu) if sg > 0 else (lo[ax] - jeu)
        co = []
        for s1, s2 in ((lo[a1] - jeu, lo[a2] - jeu), (hi[a1] + jeu, lo[a2] - jeu), (hi[a1] + jeu, hi[a2] + jeu), (lo[a1] - jeu, hi[a2] + jeu)):
            p = [0.0, 0.0, 0.0]; p[ax], p[a1], p[a2] = val, s1, s2; co.append(tuple(p))
        o = mesh_obj("%s_%s" % (nom, nomf), co, [(0, 1, 2, 3)], [(0, 0), (1, 0), (1, 1), (0, 1)], coll, mat)
        n = Vector((0, 0, 0)); n[ax] = sg
        if o.data.polygons[0].normal.dot(n) < 0: o.data.flip_normals()
        obs.append(o)
    return obs


# ------------------------------------------------------------------ hublot
_SAILLIE = 0.042   # saillie nominale de l'anneau source (m)


def _prof_anneau(r_ext, r_int, saillie):
    s, k = saillie / _SAILLIE, (r_ext - r_int) / 0.06
    return [(r_int, 0.010 * s), (r_int + 0.006 * k, 0.030 * s), (r_int + 0.025 * k, 0.042 * s), (r_ext - 0.012 * k, 0.040 * s),
            (r_ext, 0.028 * s), (r_ext + 0.003 * k, 0.004 * s), (r_ext, 0.0)]


def _z_vitre(r, r_int, saillie, bombe):
    """Cote de la vitre bombee au rayon r (bord a 0,010 x saillie/0,042, centre a bord + bombe)."""
    return 0.010 * saillie / _SAILLIE + bombe * sqrt(max(0.0, 1.0 - (min(r, r_int) / r_int) ** 2))


def _prof_plat(r_ext, r_int, saillie, largeur_plate=None, gradins=2, h_gradin=0.003, levre=0.004, bague=0.008):
    """Profil d'anneau « plat a gradins » : (points, bandes). Parcours r croissant (normales +z) : pied interieur,
    levre interieure (saillie z0 + 4 mm, large de `levre`), puis face plate large en gradins descendants vers
    l'exterieur (gradins + 1 bandes egales, marches de h_gradin), bague exterieure relevee a z0, flanc exterieur.
    z0 = saillie. largeur_plate = largeur radiale de la face plate (None = tout l'espace libre). bandes = [(r0, r1, z)]."""
    z0 = saillie; zb = 0.010 * saillie / _SAILLIE; gradins = max(0, int(gradins))
    r_a = r_int + levre                                   # debut de la face plate
    dispo = max(1e-4, (r_ext - bague) - r_a)
    L = dispo if largeur_plate is None else min(float(largeur_plate), dispo)
    r_b = r_a + L                                         # fin de la face plate = pied de la bague
    r_bague = min(r_b, r_ext - 0.001)
    w = L / (gradins + 1)
    pts = [(r_int, zb), (r_int + 0.0015, z0 + 0.004), (r_a - 0.0005, z0 + 0.004), (r_a, z0)]
    bandes = []
    for g in range(gradins + 1):
        z = z0 - g * h_gradin; r0, r1 = r_a + g * w, r_a + (g + 1) * w
        if g > 0: pts.append((r0, z))                     # marche (descente verticale)
        bandes.append((r0, r1, z)); pts.append((r1 if g == gradins else r0 + w, z))
    zl = z0 - gradins * h_gradin
    pts += [(r_bague, z0), (r_ext - 0.001, z0), (r_ext, 0.6 * z0), (r_ext, 0.0)]
    # eliminer les doublons de rayon + remonter le dernier gradin au pied de la bague
    out = []
    for p in pts:
        if out and abs(out[-1][0] - p[0]) < 1e-9 and abs(out[-1][1] - p[1]) < 1e-9: continue
        out.append(p)
    return out, bandes


def face_anneau(r_ext, r_int, saillie=_SAILLIE, profil="tube", largeur_plate=None, gradins=2, h_gradin=0.003):
    """(rayon des rivets par defaut, cote z de la face plate de l'anneau a ce rayon) : milieu de la partie plate.
    profil='plat' : milieu du gradin central (memes parametres que hublot())."""
    if profil == "plat":
        _, bandes = _prof_plat(r_ext, r_int, saillie, largeur_plate, gradins, h_gradin)
        r0, r1, z = bandes[len(bandes) // 2]; return (r0 + r1) / 2, z
    p = _prof_anneau(r_ext, r_int, saillie); (ra, za), (rb, zb) = p[2], p[3]; rr = (ra + rb) / 2
    return rr, za + (zb - za) * (rr - ra) / (rb - ra)


def hublot(nom, centre, axe, r_ext, r_int, r_trou, bombe=0.03, mat_anneau=None, mat_verre=None, saillie=_SAILLIE, haut=(0, 0, 1), segs=128, coll=None,
           profil="tube", largeur_plate=None, gradins=2, h_gradin=0.003):
    """Anneau tourne (profil source, saillie 42 mm) + vitre bombee (bord sur le bord interieur de l'anneau, centre a +bombe).
    centre = centre du trou SUR la tole (z = 0), axe = normale sortante. r_trou = rayon du trou de tole : seulement
    controle (r_int < r_trou < r_ext) ; l'anneau couvre le bord crenele. Rend (anneau, verre).
    profil='tube' (defaut, inchange) | 'plat' : face avant plate large a gradins (largeur_plate = largeur radiale de la
    face plate, None = tout l'espace ; gradins = nombre de marches ; h_gradin = hauteur d'une marche en m), levre interieure,
    bague exterieure. Rivets : face_anneau(..., profil='plat', memes parametres) donne (rayon, z) pour rivets_cercle."""
    assert r_int < r_trou < r_ext, "hublot : il faut r_int < r_trou < r_ext"
    assert profil in ("tube", "plat"), "hublot : profil = 'tube' ou 'plat'"
    M = repere(centre, axe, haut)
    prof = _prof_anneau(r_ext, r_int, saillie) if profil == "tube" else _prof_plat(r_ext, r_int, saillie, largeur_plate, gradins, h_gradin)[0]
    an = tour(nom + "_anneau", prof, M, segs, mat_anneau, coll)
    zb = 0.010 * saillie / _SAILLIE
    pv = [(0.0, zb + bombe)] + [(r_int * sin(a), zb + bombe * cos(a)) for a in np.linspace(0.05, pi / 2, 10)]
    ve = tour(nom + "_verre", pv, M, 96, mat_verre, coll)
    return an, ve


def joint_hublot(nom, centre, axe, r_ext, r_int, bombe=0.03, saillie=_SAILLIE, mat=None, haut=(0, 0, 1), segs=128, coll=None):
    """Joint caoutchouc (2 tours fusionnes en UN objet) : interieur EPAIS qui mord sur la vitre (sa levre suit le bombe
    reel de la vitre), exterieur au pied de l'anneau (cotes absolues, mm). Memes centre / axe / rayons que hublot()."""
    s = saillie / _SAILLIE; ri, re = r_int, r_ext
    inn = [(ri + 0.0005, 0.009), (ri - 0.012, 0.018), (ri - 0.017, 0.024), (ri - 0.016, 0.031), (ri - 0.010, 0.038),
           (ri - 0.001, 0.042), (ri + 0.007, 0.040), (ri + 0.012, 0.035), (ri + 0.009, 0.031)]
    inn = [(r, z * s + _z_vitre(r, ri, saillie, bombe) - _z_vitre(r, ri, saillie, 0.03)) for r, z in inn]
    ext = [(re - 0.0005, -0.001), (re + 0.009, -0.0005), (re + 0.0115, 0.004), (re + 0.010, 0.009), (re + 0.004, 0.0125), (re + 0.001, 0.012)][::-1]   # sens horaire : normales sortantes
    return fusion(nom, [_geo_tour(p, segs) + (True, 0) for p in (inn, ext)], (mat,), repere(centre, axe, haut), coll)


# ------------------------------------------------------------------ rivets
def _exclu(exclure, u, v):
    if exclure is None: return False
    if callable(exclure): return bool(exclure(u, v))
    return any(u0 <= u <= u1 and v0 <= v <= v1 for (u0, u1, v0, v1) in exclure)


def rivets_cercle(nom, centre, axe, rayon_cercle, n=10, r=0.0046, exclure=None, mat=None, h=None, enfonce=0.0015, phase=0.14, haut=(0, 0, 1), segs=20, coll=None):
    """n domes (rayon r, hauteur h = 0,61 r par defaut, pied `enfonce` sous l'appui) sur un cercle, fusionnes en UN objet.
    centre = centre du cercle SUR la face d'appui (ex. centre hublot + axe x face_anneau()[1]). exclure = fonction (u, v)
    -> True pour sauter, ou liste de boites (u0, u1, v0, v1), en coords locales du repere (centre, axe, haut).
    Rend l'objet (None si tout est exclu) ; obj["n_rivets"] = nombre pose."""
    h = 0.6087 * r if h is None else h; parts = []
    for i in range(n):
        a = 2 * pi * i / n + phase; u, v = rayon_cercle * cos(a), rayon_cercle * sin(a)
        if _exclu(exclure, u, v): continue
        co, f = _geo_dome(r, h, enfonce, segs); parts.append(([(x + u, y + v, z) for x, y, z in co], f, True, 0))
    if not parts: return None
    o = fusion(nom, parts, (mat,), repere(centre, axe, haut), coll); o["n_rivets"] = len(parts); return o


def rivets_points(nom, points, normale, r, mat=None, h=None, enfonce=0.0015, segs=20, coll=None):
    """Un dome par point MONDE (sur la face d'appui), normale commune ; fusionnes en UN objet (coords monde)."""
    h = 0.6087 * r if h is None else h; parts = []
    for p in points:
        co, f = _geo_dome(r, h, enfonce, segs); parts.append((_xf(co, repere(p, normale)), f, True, 0))
    o = fusion(nom, parts, (mat,), None, coll); o["n_rivets"] = len(parts); return o


# ------------------------------------------------------------------ tambour
def ouvrir_face_avant(o, axe=(0, -1, 0), tol=0.99):
    """Retire du maillage `o` (caisson, ex. boite) les faces dont la normale MONDE est alignee avec `axe` (dot > tol) et qui
    sont les plus avancees le long de `axe` : la face avant devant le tambour. Rend le nombre de faces retirees.
    Le caisson reste un maillage ouvert (face avant absente) : prevoir la tole / le cadre avant a part."""
    ax = Vector(axe).normalized(); M = o.matrix_world
    bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table()
    cand = [(f, (M @ f.calc_center_median()).dot(ax)) for f in bm.faces if (M.to_3x3() @ f.normal).normalized().dot(ax) > tol]
    if not cand: bm.free(); return 0
    mx = max(d for _, d in cand); sup = [f for f, d in cand if d > mx - 1e-6]
    bmesh.ops.delete(bm, geom=sup, context="FACES_ONLY"); bm.to_mesh(o.data); bm.free(); o.data.update(); return len(sup)


def tambour(nom, centre, axe, rayon, profondeur, n_ailettes=3, mat=None, mat_ailette=None, levre=0.02, base=0.034, sommet=0.020,
            hauteur=0.026, r_moyeu=0.046, phase=0.28, haut=(0, 0, 1), segs=64, coll=None):
    """Tambour tourne (cuve de rayon `rayon` sur `profondeur` DERRIERE la tole, z < 0, levre evasee jusqu'a rayon + levre
    a z = 0) + n ailettes trapezes (base, sommet, hauteur radiale ; base 2 mm dans la paroi) + moyeu tourne au fond.
    Un objet, indices de matiere : 0 = cuve (mat), 1 = ailettes + moyeu (mat_ailette). centre = centre sur la tole.
    Source : rayon = r_trou - 0,01, profondeur 0,32 ; ailettes de 0,094 a 0,9375 x profondeur.
    ATTENTION : le caisson ne doit pas avoir de face avant devant le tambour, sinon la vitre est opaque (la face pleine
    masque le tambour et le verre). Retirer la face avant du caisson : ouvrir_face_avant(caisson, axe)."""
    P, R = profondeur, rayon
    parts = [_geo_tour([(0.0, -P), (R, -P), (R, -levre), (R + levre, 0.0)], segs) + (True, 0)]
    za, zb = -0.09375 * P, -0.9375 * P
    for i in range(n_ailettes):
        a = 2 * pi * i / n_ailettes + phase; er, et = (cos(a), sin(a)), (-sin(a), cos(a)); co = []
        for z in (za, zb):
            for r_, w_ in ((R + 0.002, base / 2), (R + 0.002 - (hauteur + 0.002), sommet / 2)):   # cet ordre = normales sortantes (mesure 18/18)
                for s in (-1, 1): co.append((r_ * er[0] + s * w_ * et[0], r_ * er[1] + s * w_ * et[1], z))
        parts.append((co, _geo_boite(0, 1, 0, 1, 0, 1)[1], False, 1))
    k = r_moyeu / 0.046
    parts.append(_geo_tour([(0.0, zb), (0.035 * k, zb), (0.045 * k, -0.96875 * P), (r_moyeu, -0.9984 * P)], 48) + (True, 1))
    return fusion(nom, parts, (mat, mat_ailette), repere(centre, axe, haut), coll)


# ------------------------------------------------------------------ charniere, tiroir, plaque
def charniere(nom, matrice, larg, haut, ep, pions=2, mat=None, mat_pion=None, cote=1, enfonce=0.002, r_goujon=0.006, mat_goujon=None, coll=None):
    """Plaque epaisse (u +-larg/2, v +-haut/2, z de -enfonce a ep ; Bevel 5 mm 3 seg + WN) qui peut chevaucher un anneau
    plus bas qu'elle ; `pions` pions arrondis (Bevel 10 mm 5 seg + WN) qui depassent la plaque (z 0,83 ep -> 1,33 ep) du
    cote u = cote x larg/2 (axe de rotation) ; un goujon dome par pion, pose sur la plaque, du cote oppose.
    Source : larg 0,08, haut 0,21, ep 0,048 (anneau 0,042). Rend (plaque, [pions], goujons).
    `pions` : entier (defaut 2) ; True = defaut (2) ; False ou 0 = plaque a vis SEULEMENT, sans pion ni goujon : 4 vis domees
    (r_goujon) aux coins, rend (plaque, [], vis)."""
    M = _M(matrice)
    pl = biseau(boite(nom + "_plaque", -larg / 2, larg / 2, -haut / 2, haut / 2, -enfonce, ep, M, mat, coll), 0.005, 3)
    if pions is True: pions = 2
    if not pions:
        mg = 0.012; pts = [tuple(M @ Vector((su * (larg / 2 - mg), sv * (haut / 2 - mg), ep))) for su in (-1, 1) for sv in (-1, 1)]
        nrm = (M.to_3x3() @ Vector((0, 0, 1))).normalized()
        vis = rivets_points(nom + "_vis", pts, nrm, r_goujon, mat_goujon if mat_goujon is not None else mat, h=0.6667 * r_goujon, coll=coll)
        return pl, [], vis
    vz =[0.0] if pions == 1 else list(np.linspace(-0.3238 * haut, 0.3238 * haut, pions))
    ua, ub = sorted((cote * (larg / 2 - 0.400 * larg), cote * (larg / 2 - 0.025 * larg)))
    po = []
    for k, v in enumerate(vz):
        o = boite("%s_pion%d" % (nom, k), ua, ub, v - 0.1333 * haut, v + 0.1333 * haut, 0.8333 * ep, 1.3333 * ep, M, mat_pion, coll)
        for p in o.data.polygons: p.use_smooth = True
        po.append(biseau(o, 0.010, 5))
    ug = -cote * (larg / 2 - 0.020)
    pts = [tuple(M @ Vector((ug, v, ep))) for v in vz]
    nrm = (M.to_3x3() @ Vector((0, 0, 1))).normalized()
    go = rivets_points(nom + "_goujons", pts, nrm, r_goujon, mat_goujon if mat_goujon is not None else mat, h=0.6667 * r_goujon, coll=coll)
    return pl, po, go


def tiroir(nom, matrice, larg, haut, saillie, mat=None, mat_gorge=None, mat_fente=None, mat_levre=None, enfonce=0.002, coll=None):
    """Tiroir a lessive : facade (u +-larg/2, v +-haut/2, z -enfonce -> saillie, Bevel 3 mm) ; gorge sombre RAPPORTEE
    (tole non trouee : anneau arrondi 6 mm autour, z -0,002 -> 0,003) ; fente de prise noire dans le haut de la facade ;
    levre metal au-dessus de la fente. Source : 0,16 x 0,088, saillie 0,018. Rend (facade, gorge, fente, levre)."""
    M = _M(matrice); L, H = larg / 2, haut / 2
    fa = biseau(boite(nom + "_facade", -L, L, -H, H, -enfonce, saillie, M, mat, coll), 0.003)
    go = anneau(nom + "_gorge", rrect(-L - 0.006, L + 0.006, -H - 0.006, H + 0.006, 0.004), rrect(-L, L, -H, H, 0.002), -0.002, 0.003, M, mat_gorge, coll)
    fe = boite(nom + "_fente", -L + 0.025, L - 0.025, 0.1136 * haut, 0.2955 * haut, saillie - 0.001, saillie + 0.0015, M,
               mat_fente if mat_fente is not None else mat_gorge, coll)
    lv = biseau(boite(nom + "_levre", -L + 0.023, L - 0.023, 0.2955 * haut, 0.3523 * haut, saillie - 0.001, saillie + 0.009, M,
                      mat_levre if mat_levre is not None else mat, coll), 0.0015)
    return fa, go, fe, lv


def plaque_rivetee(nom, matrice, larg, haut, ep=0.004, enfonce=0.002, mat=None, r_rivet=0.0028, marge=0.008, mat_rivet=None, coll=None):
    """Plaque posee a plat : boite (z de -enfonce a ep = saillie visible ; face arriere DANS la tole pour couvrir le
    deplacement), Bevel 1,5 mm, 4 rivets domes a `marge` des bords, poses sur sa face. Source : 0,08 x 0,05, saillie 5 mm.
    Rend (plaque, rivets)."""
    M = _M(matrice)
    pl = biseau(boite(nom, -larg / 2, larg / 2, -haut / 2, haut / 2, -enfonce, ep, M, mat, coll), 0.0015)
    pts = [tuple(M @ Vector((su * (larg / 2 - marge), sv * (haut / 2 - marge), ep))) for su in (-1, 1) for sv in (-1, 1)]
    nrm = (M.to_3x3() @ Vector((0, 0, 1))).normalized()
    ri = rivets_points(nom + "_rivets", pts, nrm, r_rivet, mat_rivet if mat_rivet is not None else mat, h=0.643 * r_rivet, coll=coll)
    return pl, ri
