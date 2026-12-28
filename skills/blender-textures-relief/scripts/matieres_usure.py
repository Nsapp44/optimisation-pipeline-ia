"""matieres_usure.py : matieres d'usure validees sur une machine rouillee (19-22/11/2026),
extraites en UN module bpy reutilisable. Copie + parametrage de la source validee (aucune nouvelle recette).
Toutes les longueurs en METRES (relief en mm), densites des cartes en px/m. Aucune cote de la machine en dur : seules les
constantes de MATIERE (couleurs, rugosites, echelles de bruit, seuils) sont reprises en valeurs par defaut.

Usage (Blender 5.0, Cycles) :
    import sys; sys.path.append(r"~/.claude/skills/blender-textures-relief/scripts")
    import matieres_usure as mu
    m = mu.mat_metal_use("anneau", centre=(0, 0, 0), axe="z", rayon=(0.19, 0.25), vertical="y")

Piece -> fonction (source validee)
| piece                                   | fonction                         | source                         |
|-----------------------------------------|----------------------------------|--------------------------------|
| tole peinte ecaillee rouillee (facade)  | mat_cartes(mode="deplacement")   | mat_carte l.588 (+ m44 cartes) |
| tole des flancs / dessus / dos (vue de  | mat_cartes(mode="bump",          | _m49_mat_tour l.443, vec_flanc |
|   biais, maillage peu dense)            |   coord="objet", ppm=...)        |                                |
| metal nu qui rouille COMME la tole      | mat_metal_depuis_cartes          | mat_metal l.613 + m43 + m45    |
|   (charniere, gonds, loquet, plaques)   |                                  |                                |
| metal chrome terni + piqures + rouille  | mat_metal_use (cylindrique si    | m48 l.303 (base m47)           |
|   + coulures (anneau de hublot, tube)   |   centre/axe/rayon, sinon plan)  |                                |
| vitre sale (hublot)                     | mat_verre_sale                   | mat_verre l.740                |
| tambour inox perfore                    | mat_tambour_perfore              | mat_tambour l.749              |
| joint caoutchouc noir                   | mat_caoutchouc                   | m49 l.514 (mat_use #0C0B0A)    |
| rivets / goujons rouilles               | mat_rivet                        | m49 l.583                      |
| aplat (caisson, fente, ailette)         | mat_uni                          | mat_uni l.630                  |
| petit objet vieilli generique           | mat_use                          | mat_use l.636                  |

Pieges (payes sur la machine) :
- Specular IOR Level = 0 sur la tole peinte et sur TOUT metal qui porte de la rouille : le speculaire 0,5 pose un voile
  blanc qui rend la rouille rosee (m43). Le verre garde 0,1, le plastique (mat_use) 0,4.
- Metallic BINAIRE : 1 - (rouille > 0,5), jamais un fondu (la rouille est un oxyde, pas un metal a moitie).
  Exception copiee telle quelle : mat_use / mat_rivet (metallic = metal - rouille, continu ; valide m49, a surveiller).
- Cartes de donnees (rugosite, hauteur, masque) en Non-Color ; albedo seul en sRGB. Hauteur PNG 16 bits, milieu 0,5.
- Vrai deplacement (mode="deplacement") : maillage dense (pas <= 1-4 mm, ou grille + Subsurf SIMPLE) sinon rien ne bouge ;
  le relief des cartes ne varie que de ~0,06 entre peinture et rouille : Scale 4 mm = marche reelle ~0,25 mm (m42), donc
  relief_mm 4 = valeur validee, pas une amplitude physique.
- Pieces de revolution (anneau, levres) : motif en coordonnees CYLINDRIQUES (mat_metal_use centre/axe/rayon), jamais une
  projection plane (taches etirees sur les levres, m46 « la texture ne suit pas la forme »).
- Deux matieres ne lisent jamais la meme carte sauf volonte explicite (mat_metal_depuis_cartes = « la meme rouille que la
  tole », decision l'utilisateur m45).
- Coordonnees Objet = metres de l'objet : objet a l'echelle 1 (appliquer l'echelle), sinon les tailles de motif changent.
- mat_verre_sale et mat_tambour_perfore lisent les coordonnees Generated (boite englobante) comme l'original : la taille des
  trous / taches depend de la taille de l'objet (valide pour un tambour de ~0,4 m).
"""
import os
import bpy

__all__ = ["hx", "mat_cartes", "mat_metal_depuis_cartes", "mat_metal_use", "mat_verre_sale", "mat_tambour_perfore",
           "mat_caoutchouc", "mat_uni", "mat_rivet", "mat_use"]

_AX = {"x": "X", "y": "Y", "z": "Z"}


def hx(h):
    """'#RRGGBB' sRGB -> RGBA lineaire (Base Color)."""
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


# ------------------------------------------------------------------ outils de noeuds (une seule copie, ex m47/m48)
class _G:
    """Petit constructeur de noeuds sur un node_tree (math, bruit, lisse, mixc, mixf de m48)."""

    def __init__(self, m):
        self.N = m.node_tree.nodes; self.L = m.node_tree.links

    def lien(self, a, b):
        self.L.new(a, b)

    def math(self, op, a, c=None, d=None, clamp=False):
        n = self.N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
        for i, x in enumerate((a, c, d)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[i].default_value = x
            else: self.L.new(x, n.inputs[i])
        return n.outputs[0]

    def bruit(self, vec, ech, det, rug=0.5, dist=0.0):
        n = self.N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = ech; n.inputs["Detail"].default_value = det
        n.inputs["Roughness"].default_value = rug; n.inputs["Distortion"].default_value = dist
        if vec is not None: self.L.new(vec, n.inputs["Vector"])
        return n.outputs["Fac"]

    def lisse(self, x, lo, hi, a=0.0, c=1.0):
        n = self.N.new("ShaderNodeMapRange"); n.interpolation_type = "SMOOTHSTEP"; self.L.new(x, n.inputs["Value"])
        for k, val in (("From Min", lo), ("From Max", hi), ("To Min", a), ("To Max", c)): n.inputs[k].default_value = val
        return n.outputs["Result"]

    def plage(self, x, a, c):
        """MapRange lineaire 0..1 -> a..c."""
        n = self.N.new("ShaderNodeMapRange"); n.inputs["To Min"].default_value = a; n.inputs["To Max"].default_value = c
        self.L.new(x, n.inputs["Value"]); return n.outputs["Result"]

    def mixc(self, f, a, c):
        n = self.N.new("ShaderNodeMix"); n.data_type = "RGBA"; self.L.new(f, n.inputs["Factor"])
        for k, x in (("A", a), ("B", c)):
            if isinstance(x, tuple): n.inputs[k].default_value = x
            else: self.L.new(x, n.inputs[k])
        return n.outputs["Result"]

    def mixf(self, f, a, c):
        n = self.N.new("ShaderNodeMix"); n.data_type = "FLOAT"; self.L.new(f, n.inputs["Factor"])
        for k, x in (("A", a), ("B", c)):
            if isinstance(x, (int, float)): n.inputs[k].default_value = x
            else: self.L.new(x, n.inputs[k])
        return n.outputs["Result"]


def _nouvelle(nom):
    m = bpy.data.materials.new(nom); m.use_nodes = True
    return m, m.node_tree.nodes["Principled BSDF"], m.node_tree.nodes["Material Output"]


def _charge(N, chemin, donnees):
    n = N.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(chemin, check_existing=True)
    n.image.colorspace_settings.name = "Non-Color" if donnees else "sRGB"; n.extension = "EXTEND"
    return n


def _fichiers(dossier, prefixe, fichiers):
    """Chemins des 4 cartes : <prefixe>_<cle>.png, ou fichiers = {cle: nom} pour des noms differents."""
    f = fichiers or {}
    return {k: os.path.join(dossier, f.get(k, f"{prefixe}_{k}.png")) for k in ("albedo", "rugosite", "hauteur", "masque")}


def _axe(s):
    """'y' -> ('Y', +1) ; '-x' -> ('X', -1) (miroir)."""
    s = s.strip().lower(); sg = -1.0 if s.startswith("-") else 1.0
    return _AX[s.lstrip("+-")], sg


def _vec_objet(g, axes, ppm, origine, taille_px):
    """Vecteur image en coordonnees Objet : u = sg * (coord_u - o_u) * ppm_u / largeur_px (idem v).
    ppm = px/m, nombre (isotrope, m49) ou (ppm_u, ppm_v) (m45 : UV exacte d'une tole) ; origine = coordonnees Objet (m)
    du coin bas-gauche de l'image.
    AXE MIROIR ('-y', '-x'...) : l'image est lue a l'envers sur cet axe, donc l'origine n'est PLUS le bord gauche (ou bas)
    de l'image mais son bord DROIT (ou haut) : ex. axes=('-y','z'), origine=(y_bord_droit_image, z_bas). Calcul :
    u = (o - coord) * ppm / largeur_px + 1 ; verifier avec une carte test (coin colore) avant de poser le vrai albedo."""
    tc = g.N.new("ShaderNodeTexCoord"); sp = g.N.new("ShaderNodeSeparateXYZ"); cb = g.N.new("ShaderNodeCombineXYZ")
    g.lien(tc.outputs["Object"], sp.inputs[0])
    pu, pv = (ppm, ppm) if isinstance(ppm, (int, float)) else ppm
    for s, p, o_, px, dst in ((axes[0], pu, origine[0], taille_px[0], "X"), (axes[1], pv, origine[1], taille_px[1], "Y")):
        ax, sg = _axe(s); k = sg * p / px
        ma = g.N.new("ShaderNodeMath"); ma.operation = "MULTIPLY_ADD"; g.lien(sp.outputs[ax], ma.inputs[0])
        ma.inputs[1].default_value = k; ma.inputs[2].default_value = -k * o_ + (1.0 if sg < 0 else 0.0)
        g.lien(ma.outputs[0], cb.inputs[dst])
    return cb.outputs[0]


# ------------------------------------------------------------------ tole peinte ecaillee (mat_carte, _m49_mat_tour)
def mat_cartes(nom, dossier, prefixe, ppm=None, relief_mm=4.0, mode="bump", coord="uv", axes=("y", "z"), origine=(0.0, 0.0),
               fichiers=None):
    """Tole peinte ecaillee rouillee d'apres les cartes <prefixe>_albedo/_rugosite/_hauteur(/_masque).png de `dossier`
    (format cartes_usure.py / faire_cartes_m44_ecailles.py : albedo sRGB, rugosite L, hauteur uint16 milieu 0,5).
    albedo -> Base Color (sRGB) ; rugosite -> Roughness (Non-Color) ; hauteur -> Displacement (Midlevel 0,5, Scale relief_mm)
    -> sortie Displacement. Metallic 0, Specular IOR Level 0 EN DUR. Le masque n'est pas lu ici (il sert au metal).
    mode  : "deplacement" = vrai deplacement (displacement_method BOTH, maillage DENSE requis) ; "bump" = bump seul.
    coord : "uv" = UV de l'objet (0..1 = toute l'image, EXTEND ; ppm ignore) ;
            "objet" = coordonnees Objet (m) : axes = (axe u, axe v) parmi x/y/z, prefixe '-' = miroir ; ppm px/m (nombre
            ou (u, v)) ; origine = coin bas-gauche de l'image en coordonnees Objet ; images en REPEAT (aucun bord etire).
    fichiers : {cle: nom de fichier} pour des cartes nommees autrement (cles albedo, rugosite, hauteur, masque)."""
    m, b, out = _nouvelle(nom); g = _G(m)
    m.displacement_method = "BOTH" if mode == "deplacement" else "BUMP"
    ch = _fichiers(dossier, prefixe, fichiers)
    im = {k: _charge(g.N, ch[k], k != "albedo") for k in ("albedo", "rugosite", "hauteur")}
    if coord == "objet":
        if ppm is None: raise ValueError("mat_cartes coord='objet' : ppm (px/m) requis")
        vec = _vec_objet(g, axes, ppm, origine, tuple(im["albedo"].image.size))
        for n in im.values(): g.lien(vec, n.inputs["Vector"]); n.extension = "REPEAT"
    g.lien(im["albedo"].outputs["Color"], b.inputs["Base Color"]); g.lien(im["rugosite"].outputs["Color"], b.inputs["Roughness"])
    b.inputs["Metallic"].default_value = 0.0; b.inputs["Specular IOR Level"].default_value = 0.0
    dp = g.N.new("ShaderNodeDisplacement"); dp.inputs["Midlevel"].default_value = 0.5; dp.inputs["Scale"].default_value = relief_mm / 1000.0
    g.lien(im["hauteur"].outputs["Color"], dp.inputs["Height"]); g.lien(dp.outputs["Displacement"], out.inputs["Displacement"])
    return m


# ------------------------------------------------------------------ metal nu qui lit les cartes de la tole (mat_metal + m43 + m45)
def mat_metal_depuis_cartes(nom, dossier, prefixe, ppm, origine=(0.0, 0.0), axes=("y", "z"), relief_mm=4.0, coord="objet",
                            base="#8C8A80", rugosite=0.28, seuil=0.5, fichiers=None):
    """Metal nu (charniere, gonds, loquet, plaques) qui rouille EXACTEMENT comme la tole voisine (m45) : memes cartes lues
    en coordonnees Objet (axes, ppm, origine comme mat_cartes ; pour reprendre la UV d'une tole de L x H m sur une image
    de wpx x hpx : ppm=(wpx/L, hpx/H), origine = coin bas-gauche de la tole), images en REPEAT.
    masque = max(R rouille, G croute) > seuil -> rouille BINAIRE : metallic = 1 - masque ; couleur = base (metal) ou albedo
    de la tole ; rugosite = bruit 60 entre 0,75 et 1,25 x rugosite (metal) ou carte de rugosite ; Bump(hauteur, Distance
    relief_mm). Specular IOR Level 0 (m43). coord="uv" : UV de l'objet a la place."""
    m, b, out = _nouvelle(nom); g = _G(m)
    b.inputs["Specular IOR Level"].default_value = 0.0
    ch = _fichiers(dossier, prefixe, fichiers)
    im = {k: _charge(g.N, ch[k], k != "albedo") for k in ("albedo", "rugosite", "hauteur", "masque")}
    if coord == "objet":
        vec = _vec_objet(g, axes, ppm, origine, tuple(im["masque"].image.size))
        for n in im.values(): g.lien(vec, n.inputs["Vector"]); n.extension = "REPEAT"
    sr = g.N.new("ShaderNodeSeparateColor"); g.lien(im["masque"].outputs["Color"], sr.inputs[0])
    msk = g.math("GREATER_THAN", g.math("MAXIMUM", sr.outputs["Red"], sr.outputs["Green"]), seuil)
    g.lien(g.mixc(msk, hx(base), im["albedo"].outputs["Color"]), b.inputs["Base Color"])
    g.lien(g.math("SUBTRACT", 1.0, msk), b.inputs["Metallic"])
    tc = g.N.new("ShaderNodeTexCoord")
    rg = g.plage(g.bruit(tc.outputs["Object"], 60.0, 2.0), rugosite * 0.75, rugosite * 1.25)
    g.lien(g.mixf(msk, rg, im["rugosite"].outputs["Color"]), b.inputs["Roughness"])
    bp = g.N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 1.0; bp.inputs["Distance"].default_value = relief_mm / 1000.0
    g.lien(im["hauteur"].outputs["Color"], bp.inputs["Height"]); g.lien(bp.outputs["Normal"], b.inputs["Normal"])
    return m


# ------------------------------------------------------------------ metal chrome terni, piqures, rouille, coulures (m48)
def mat_metal_use(nom, centre=None, axe=None, rayon=None, terni=1.0, piqures=1.0, rouille=1.0, coulures=1.0, echelle=1.0,
                  vertical="z", relief_mm=4.0):
    """Metal chrome terni et rouille, 100 % procedural en coordonnees Objet (m48, version validee par l'utilisateur le 21/11).
    Couleurs : chrome #86847A -> terni #443E36 ; coulures #4A3422 ; rouille #1E150E..#362A1E (= p10..p90 de l'albedo de
    la tole sous son masque, 30/21/14..54/42/30 sRGB). Rugosite : metal 0,21-0,35 (bruit 60), terni 0,58, rouille 0,70-0,90.
    Metallic = 1 - (rouille > 0,5). Specular IOR Level 0. Bump Distance relief_mm : grain rouille 0,80, terni 0,10,
    marbrure 0,04, piqures en creux -0,08.
    Couches : terni (marbrure 16 + 130 le long de l'anneau + grain 420) ; piqures (Voronoi 170, rayon 0,15-0,40, grappes =
    bruit 7, aureole sombre) ; rouille (fleurs bruit 22, bord dechire 0,22, aureole ternie) ; coulures (bruit 260 etire x20
    le long de `vertical`, seuil 0,64-0,74). Curseurs terni / piqures / rouille / coulures : 0 = couche absente, 1 = m48 ;
    rouille dose par le seuil comme M47_ROUILLE (0,585 + 0,14 x (1 - rouille)). echelle multiplie toutes les frequences
    (2 = motif 2x plus fin).
    Cylindrique (anneau, tube) : centre = (x, y, z) Objet, axe = 'x'/'y'/'z' (axe de revolution), rayon = (r_int, r_ext)
    ou r_ext seul (r_int = 0,76 r_ext comme le hublot) ; motif lu en (direction x R0, rayon x 2,2 + profondeur), sans
    couture ; rouille un peu plus dense sur les levres (+0,05) et en bas (+0,08) ; coulures plus fortes en bas.
    Plan (centre None) : motif en coordonnees Objet brutes, ni levre ni biais bas, coulures uniformes.
    vertical : axe Objet qui monte dans le monde (coulures et biais bas ; 'y' pour un tore pose debout par rotation X 90)."""
    m, b, out = _nouvelle(nom); g = _G(m); e = float(echelle)
    b.inputs["Specular IOR Level"].default_value = 0.0
    tc = g.N.new("ShaderNodeTexCoord"); V = tc.outputs["Object"]
    sp = g.N.new("ShaderNodeSeparateXYZ"); g.lien(V, sp.inputs[0])
    vax, _ = _axe(vertical)
    zero = g.math("MULTIPLY", sp.outputs["X"], 0.0)
    cyl = centre is not None and axe is not None and rayon is not None
    if cyl:
        re, ri = (rayon, 0.76 * rayon) if isinstance(rayon, (int, float)) else (rayon[1], rayon[0])
        ia = "XYZ".index(_AX[axe.lower()]); tr = [k for k in "XYZ" if "XYZ".index(k) != ia]
        du = g.math("SUBTRACT", sp.outputs[tr[0]], centre["XYZ".index(tr[0])])
        dv = g.math("SUBTRACT", sp.outputs[tr[1]], centre["XYZ".index(tr[1])])
        da = g.math("SUBTRACT", sp.outputs["XYZ"[ia]], centre[ia])
        r = g.math("MAXIMUM", g.math("SQRT", g.math("ADD", g.math("MULTIPLY", du, du), g.math("MULTIPLY", dv, dv))), 0.01)
        R0 = 0.5 * (re + ri)
        cb = g.N.new("ShaderNodeCombineXYZ")
        g.lien(g.math("MULTIPLY", g.math("DIVIDE", du, r), R0), cb.inputs["X"]); g.lien(g.math("MULTIPLY", g.math("DIVIDE", dv, r), R0), cb.inputs["Y"])
        g.lien(g.math("MULTIPLY_ADD", r, 2.2, da), cb.inputs["Z"]); Vc = cb.outputs[0]
        # hauteur relative au centre (biais bas) : axe vertical s'il est transverse, sinon 2e axe transverse
        dz = g.math("SUBTRACT", sp.outputs[vax], centre["XYZ".index(vax)]) if vax != "XYZ"[ia] else dv
    else:
        Vc = V
    fin = g.bruit(V, 110.0 * e, 3.0); finc = g.math("SUBTRACT", fin, 0.5)                 # grain moyen (~9 mm)
    grain = g.bruit(V, 420.0 * e, 4.0, 0.6); grainc = g.math("SUBTRACT", grain, 0.5)        # grain fin (~2 mm)
    marb = g.bruit(Vc, 130.0 * e, 5.0, 0.7, 0.8)                                              # marbrure ~8 mm
    # --- terni
    T = g.lisse(g.math("MULTIPLY_ADD", finc, 0.35, g.bruit(Vc, 16.0 * e, 6.0, 0.65, 1.5)), 0.40, 0.56)
    if terni > 0:
        Tt = g.math("ADD", g.math("MULTIPLY", T, 0.55), g.math("MULTIPLY", g.lisse(marb, 0.35, 0.65), 0.45))
        Tt = g.math("MULTIPLY", g.math("MULTIPLY_ADD", grainc, 0.30, Tt), float(terni), clamp=True)
    else:
        Tt = zero
    # --- piqures
    if piqures > 0:
        vo = g.N.new("ShaderNodeTexVoronoi"); vo.feature = "F1"; vo.inputs["Scale"].default_value = 170.0 * e; g.lien(V, vo.inputs["Vector"])
        sc_ = g.N.new("ShaderNodeSeparateColor"); g.lien(vo.outputs["Color"], sc_.inputs[0])
        rayon_p = g.math("MULTIPLY_ADD", sc_.outputs["Red"], 0.25, 0.15)
        grappe = g.lisse(g.math("MULTIPLY_ADD", T, 0.12, g.bruit(V, 7.0 * e, 2.0)), 0.42, 0.52)
        ecart = g.math("SUBTRACT", rayon_p, vo.outputs["Distance"])
        pq = g.math("MULTIPLY", g.math("MULTIPLY", g.lisse(ecart, -0.04, 0.04), grappe), float(min(piqures, 1.0)))
        Tt = g.math("MAXIMUM", Tt, g.math("MULTIPLY", g.math("MULTIPLY", g.lisse(ecart, -0.40, -0.10), grappe), 0.9 * min(piqures, 1.0)))
    else:
        pq = zero
    # --- rouille
    if rouille > 0:
        val = g.math("MULTIPLY_ADD", finc, 0.22, g.bruit(Vc, 22.0 * e, 8.0, 0.7, 1.0))
        if cyl:
            levre = g.math("ADD", g.lisse(r, re - 0.020, re - 0.004), g.lisse(r, ri + 0.004, ri + 0.020, 0.6, 0.0))
            bas = g.lisse(dz, -re, re, 1.0, 0.0)
            val = g.math("ADD", val, g.math("MULTIPLY_ADD", levre, 0.05, g.math("MULTIPLY", bas, 0.08)))
        seuil = 0.585 + 0.14 * (1.0 - float(rouille))
        R = g.lisse(val, seuil - 0.02, seuil + 0.02)
        Tt = g.math("MAXIMUM", Tt, g.math("MULTIPLY", g.lisse(val, seuil - 0.07, seuil), 0.85))   # aureole ternie
    else:
        R = zero
    # --- coulures
    if coulures > 0:
        mp = g.N.new("ShaderNodeMapping"); s = [1.0, 1.0, 1.0]; s["XYZ".index(vax)] = 0.05
        mp.inputs["Scale"].default_value = s; g.lien(V, mp.inputs["Vector"])
        cl = g.lisse(g.bruit(mp.outputs["Vector"], 260.0 * e, 2.0), 0.64, 0.74)
        poids = g.lisse(dz, -re, 0.6 * re, 1.0, 0.25) if cyl else None
        cl = g.math("MULTIPLY", cl, poids) if poids is not None else cl
        cl = g.math("MULTIPLY", cl, float(min(coulures, 1.0)))
    else:
        cl = zero
    rou = g.math("MAXIMUM", R, pq)
    dur = g.math("GREATER_THAN", rou, 0.5)                                                    # metallic binaire
    metal = g.mixc(Tt, hx("#86847A"), hx("#443E36"))
    metal = g.mixc(g.math("MULTIPLY", cl, 0.55), metal, hx("#4A3422"))
    crou = g.mixc(grain, hx("#1E150E"), hx("#362A1E"))
    g.lien(g.mixc(rou, metal, crou), b.inputs["Base Color"])
    g.lien(g.math("SUBTRACT", 1.0, dur), b.inputs["Metallic"])
    rg = g.plage(g.bruit(V, 60.0 * e, 2.0), 0.21, 0.35)
    rmet = g.mixf(g.math("MAXIMUM", Tt, g.math("MULTIPLY", cl, 0.8)), rg, 0.58)
    g.lien(g.mixf(rou, rmet, g.math("MULTIPLY_ADD", grain, 0.20, 0.70)), b.inputs["Roughness"])
    if relief_mm > 0:
        ht = g.math("ADD", g.math("MULTIPLY", rou, g.math("MULTIPLY_ADD", grainc, 0.80, 0.05)), g.math("MULTIPLY", pq, -0.08))
        ht = g.math("ADD", ht, g.math("MULTIPLY", Tt, g.math("MULTIPLY", finc, 0.10)))
        ht = g.math("ADD", ht, g.math("MULTIPLY", g.math("SUBTRACT", marb, 0.5), 0.04))
        bp = g.N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 1.0; bp.inputs["Distance"].default_value = relief_mm / 1000.0
        g.lien(ht, bp.inputs["Height"]); g.lien(bp.outputs["Normal"], b.inputs["Normal"])
    return m


# ------------------------------------------------------------------ verre, tambour, aplats, petits objets
def sans_ombre(obj):
    """Aide pour la vitre : obj.visible_shadow = False (un verre Transmission qui porte ombre laisse le tambour noir,
    caustiques). A appeler sur l'objet vitre apres sa creation ; rend obj."""
    obj.visible_shadow = False
    return obj


def mat_verre_sale(nom, salete=1.0, echelle=180.0, ombre=False):
    """Vitre de hublot (mat_verre) : Transmission 1, IOR 1,12 (verre bombe vu de face, pas de loupe), Specular 0,1,
    teinte (0,88, 0,95, 0,97) ; rugosite = bruit `echelle` (coords Generated) -> rampe 0,62-0,70 de 0,04 (propre) a
    0,04 + 0,31 x salete (gouttes / taches seches ; salete 1 = 0,35 = m35, defaut inchange ;
    vitre plus sale : salete 2 a 3, rugosite plafonnee a 1). ombre=False (defaut) : un materiau ne regle pas l'ombre de
    l'objet ; il pose la propriete personnalisee m["sans_ombre"] = True et l'APPELANT doit faire sans_ombre(obj_vitre)
    (obj.visible_shadow = False), sinon le verre projette une ombre et le tambour reste noir. ombre=True : rien."""
    m, b, out = _nouvelle(nom); g = _G(m)
    b.inputs["Base Color"].default_value = (0.88, 0.95, 0.97, 1); b.inputs["Transmission Weight"].default_value = 1.0
    b.inputs["IOR"].default_value = 1.12; b.inputs["Specular IOR Level"].default_value = 0.1
    nz = g.N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = echelle
    cr = g.N.new("ShaderNodeValToRGB"); hi = min(1.0, 0.04 + 0.31 * float(salete))
    cr.color_ramp.elements[0].position = 0.62; cr.color_ramp.elements[0].color = (0.04, 0.04, 0.04, 1)
    cr.color_ramp.elements[1].position = 0.70; cr.color_ramp.elements[1].color = (hi, hi, hi, 1)
    g.lien(nz.outputs["Fac"], cr.inputs["Fac"]); g.lien(cr.outputs["Color"], b.inputs["Roughness"])
    m["sans_ombre"] = (not ombre)
    return m


def mat_tambour_perfore(nom, echelle=90.0):
    """Tambour inox perfore (mat_tambour) : Metallic 1, rugosite 0,35 ; Voronoi `echelle` (coords Generated) Distance ->
    rampe CONSTANT seuil 0,12 : trous noirs (0,005) dans l'inox (0,20/0,20/0,19)."""
    m, b, out = _nouvelle(nom); g = _G(m)
    b.inputs["Metallic"].default_value = 1.0; b.inputs["Roughness"].default_value = 0.35
    vo = g.N.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = echelle
    cr = g.N.new("ShaderNodeValToRGB"); cr.color_ramp.interpolation = "CONSTANT"; cr.color_ramp.elements[1].position = 0.12
    cr.color_ramp.elements[0].color = (0.005, 0.005, 0.005, 1); cr.color_ramp.elements[1].color = (0.20, 0.20, 0.19, 1)
    g.lien(vo.outputs["Distance"], cr.inputs["Fac"]); g.lien(cr.outputs["Color"], b.inputs["Base Color"])
    return m


def mat_uni(nom, couleur, rugosite, metal=0.0, spec=0.5):
    """Aplat : couleur '#RRGGBB', rugosite, metallic (0 ou 1), Specular IOR Level."""
    m, b, out = _nouvelle(nom)
    b.inputs["Base Color"].default_value = hx(couleur); b.inputs["Roughness"].default_value = rugosite
    b.inputs["Metallic"].default_value = metal; b.inputs["Specular IOR Level"].default_value = spec
    return m


def mat_use(nom, base, rough, metal=0.0, rouille=0.3, salete=0.4, usure=0.0, usure_col="#8A8780", ech=90.0, rouille_col="#4E2610",
            bump=0.15, usure_metal=True, ao=0.0):
    """Petit objet vieilli (coords Objet, metres ; copie de mat_use m35) : salete (taches sombres #14110E), rouille (plaques),
    usure (ecaillage montrant le metal nu), rugosite bruitee (0,8..1,3 x rough, rouille 0,85), bump bruit (Distance 2 mm),
    AO 1 cm melangee a `ao` dans la couleur (creux sales). Specular IOR Level 0,4."""
    m, b, out = _nouvelle(nom); N = m.node_tree.nodes; L = m.node_tree.links
    tc = N.new("ShaderNodeTexCoord")
    def bruit(sc, det=8.0, rg=0.55):
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = sc; n.inputs["Detail"].default_value = det; n.inputs["Roughness"].default_value = rg
        L.new(tc.outputs["Object"], n.inputs["Vector"]); return n.outputs["Fac"]
    def seuil(fac, lo, hi):
        r = N.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value = lo; r.inputs["From Max"].default_value = hi; L.new(fac, r.inputs["Value"]); return r.outputs[0]
    def mix(a, bcol, fac):
        x = N.new("ShaderNodeMix"); x.data_type = "RGBA"; L.new(fac, x.inputs["Factor"])
        for k, v in (("A", a), ("B", bcol)):
            if isinstance(v, (tuple, list)): x.inputs[k].default_value = v
            else: L.new(v, x.inputs[k])
        return x.outputs["Result"]
    f_sal = seuil(bruit(ech * 0.35, 6.0), 0.50 - salete * 0.30, 0.72)
    f_rou = seuil(bruit(ech * 0.7, 8.0), 0.78 - rouille * 0.22, 0.84 - rouille * 0.20)
    f_use = seuil(bruit(ech * 1.4, 7.0, 0.62), 0.80 - usure * 0.22, 0.86 - usure * 0.20)
    c = mix(hx(base), hx("#14110E"), f_sal)
    c = mix(c, hx(rouille_col), f_rou)
    c = mix(c, hx(usure_col), f_use)
    if ao > 0:
        a = N.new("ShaderNodeAmbientOcclusion"); a.inputs["Distance"].default_value = 0.01; L.new(c, a.inputs["Color"])
        vf = N.new("ShaderNodeValue"); vf.outputs[0].default_value = ao
        c = mix(c, a.outputs["Color"], vf.outputs[0])
    L.new(c, b.inputs["Base Color"])
    sb = N.new("ShaderNodeMath"); sb.operation = "SUBTRACT"; sb.use_clamp = True; sb.inputs[0].default_value = metal; L.new(f_rou, sb.inputs[1])
    mt = N.new("ShaderNodeMath"); mt.operation = "MAXIMUM"; L.new(sb.outputs[0], mt.inputs[0])
    if usure > 0 and usure_metal: L.new(f_use, mt.inputs[1])
    else: mt.inputs[1].default_value = 0.0
    L.new(mt.outputs[0], b.inputs["Metallic"])
    rn = N.new("ShaderNodeMapRange"); rn.inputs["To Min"].default_value = rough * 0.8; rn.inputs["To Max"].default_value = min(rough * 1.3 + 0.1, 1.0); L.new(bruit(ech * 2.2, 5.0), rn.inputs["Value"])
    rr = N.new("ShaderNodeMix"); rr.data_type = "FLOAT"; rr.inputs["B"].default_value = 0.85; L.new(rn.outputs[0], rr.inputs["A"]); L.new(f_rou, rr.inputs["Factor"])
    L.new(rr.outputs["Result"], b.inputs["Roughness"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.002
    L.new(bruit(ech * 3.0, 6.0), bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Specular IOR Level"].default_value = 0.4
    return m


def mat_caoutchouc(nom, couleur="#0C0B0A"):
    """Joint caoutchouc noir du hublot (m49) : rugosite 0,45, salete 0,5, bruit 80, bump 0,08, creux sales (AO 0,5), sans rouille."""
    return mat_use(nom, couleur, 0.45, rouille=0.0, salete=0.5, ech=80.0, bump=0.08, ao=0.5)


def mat_rivet(nom, couleur="#3E3A33"):
    """Rivets / goujons (m49) : acier sombre metal 0,8, rouille 0,5 en brun de croute #281C12, salete 0,4, bruit 400, bump 0,2."""
    return mat_use(nom, couleur, 0.5, metal=0.8, rouille=0.5, salete=0.4, ech=400.0, rouille_col="#281C12", bump=0.2)
