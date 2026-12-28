"""cartes_usure : cartes d'usure « peinture écaillée + rouille » d'un panneau de tôle (numpy + PIL + scipy, SANS Blender).
Généralise les passes m35/m43/m44 d'une machine rouillée ; aucune cote d'asset, aucun fichier externe en dur.

Chaîne complète (valeurs par défaut calibrées à 1700 px/m ; tout est converti via `ppm`) :
  1. img  = redresser(photo, quad_px, larg_m, haut_m, ppm)          # recadrage en perspective du panneau
  2. m, coul = masque_depuis_reference(img)  |  m = masque_procedural(larg_px, haut_px, ppm, taux, ...)   # 1 = rouille
  3. E    = ecailler(m, ppm, graine)                                  # bord en éclats, liseré, halo, craquelures, piqûres
  4. c    = coulures(E["masque"], ppm, n=(7, 9), depuis="haut", sources=None)   # traînées 0..1
  5. C    = cartes(E, c, albedo_peinture, ppm, palette_rouille=None)  # albedo / rugosité / hauteur / masque RGB
  6. ecrire(C, dossier, nom)  ->  <nom>_albedo.png, _rugosite.png, _hauteur.png, _masque.png
  7. planche(C, "planche.png")                                        # contrôle visuel 2x2
  8. Masque RGB : R = rouille brune, G = croûte profonde, B = coulures ; hauteur 16 bits (0,5 = peinture).
Couleurs sRGB 0..255 ; images internes float32 ; rouille = famille de bruns sombres (recette m43, pas d'orange vif).
"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.spatial import cKDTree

PPM_REF = 1700.0                                     # tous les « px » des constantes valent pour cette densité
PALETTE_M43 = dict(profond=(33, 23, 16), rouge=(50, 32, 21), moyen=(58, 41, 27), gris=(50, 43, 35), coulure=(48, 35, 24))
Y_REL = ([-0.3, 0.0, 0.5, 1.0], [0.26, 0.22, 0.15, 0.10])   # profondeur -> luminance linéaire relative à la peinture
Y_COULURE, A_COULURE, A_HALO = 0.20, 0.70, 0.30
A_CRAQ, A_LISERE, A_PIQ = 0.55, 0.45, 0.85
CROUTE_PART = 0.45                                   # part de la rouille qui devient croûte profonde (cartes)


# ---------------------------------------------------------------- outils
def blur(a, sy, sx=None):
    """Flou gaussien par FFT (sigma en px ; périodique, donc raccord de tuile)."""
    sx = sy if sx is None else sx
    a = np.asarray(a, np.float32)
    ky = np.fft.fftfreq(a.shape[0])[:, None]; kx = np.fft.rfftfreq(a.shape[1])[None, :]
    g = np.exp(-2 * np.pi ** 2 * ((sy * ky) ** 2 + (sx * kx) ** 2)).astype(np.float32)
    return np.fft.irfft2(np.fft.rfft2(a) * g, s=a.shape).astype(np.float32)


def norm(a): return ((a - a.mean()) / (a.std() + 1e-9)).astype(np.float32)
def lin(c): c = np.asarray(c, np.float32) / 255; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4).astype(np.float32)
def srgb(l): l = np.clip(l, 0, 1); return np.where(l <= 0.0031308, l * 12.92, 1.055 * l ** (1 / 2.4) - 0.055).astype(np.float32)
def Ylin(c): return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]
def chroma(t): c = lin(np.array(t, np.float32)); return c / Ylin(c)


def _bruit(rng, shape, sy, sx=None):
    return norm(blur(rng.standard_normal(shape).astype(np.float32), sy, sx))


def _voronoi(H, W, s, rng):
    """Germes sur grille agitée de pas s : indice de cellule, distance F1, F2-F1 (px), germes (y, x)."""
    gy, gx = np.mgrid[0:int(H / s) + 2, 0:int(W / s) + 2].astype(np.float32)
    pts = np.stack([(gy + rng.uniform(0.1, 0.9, gy.shape)) * s - s / 2, (gx + rng.uniform(0.1, 0.9, gx.shape)) * s - s / 2], -1).reshape(-1, 2)
    yy, xx = np.mgrid[0:H, 0:W]
    d, i = cKDTree(pts).query(np.stack([yy.ravel(), xx.ravel()], 1), k=2, workers=-1)
    return i[:, 0].reshape(H, W), d[:, 0].reshape(H, W), (d[:, 1] - d[:, 0]).reshape(H, W), pts


def _sdist(m):
    """Distance signée au bord (px) : > 0 dans le masque, < 0 dehors."""
    return np.where(m, ndimage.distance_transform_edt(m), -ndimage.distance_transform_edt(~m)).astype(np.float32)


def _taux(m): return round(100 * float(np.asarray(m).mean()), 1)


# ---------------------------------------------------------------- 1. redresser
def redresser(image_path, quad_px, larg_m, haut_m, ppm=1700):
    """Recadre en perspective un panneau de la photo. quad_px = [haut-gauche, haut-droit, bas-droit, bas-gauche]
    en pixels de la photo. Rend un ndarray (haut_m*ppm, larg_m*ppm, 3) float32 sRGB 0..255."""
    im = Image.open(image_path).convert("RGB")
    W, H = max(2, int(round(larg_m * ppm))), max(2, int(round(haut_m * ppm)))
    dst = [(0, 0), (W, 0), (W, H), (0, H)]
    A, b = [], []
    for (x, y), (u, v) in zip(dst, quad_px):          # PIL : sortie (x, y) -> entrée (u, v)
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    coef = np.linalg.solve(np.array(A, float), np.array(b, float))
    out = im.transform((W, H), Image.PERSPECTIVE, tuple(coef), Image.BICUBIC)
    return np.asarray(out).astype(np.float32)


# ---------------------------------------------------------------- 2a. masque depuis une photo
def reboucher_aleatoire(img, cache, ppm=1700, marge_mm=6, rayon_mm=15, graine=0):
    """Rebouche les pixels `cache` (bool H x W : pièces, hublot, charnières...) avec des pixels VISIBLES tirés au hasard
    dans leur voisinage (rayon_mm), jamais avec un aplat (un aplat crée une fausse classe aux k-moyennes : porte 43,8 %
    de « rouille »). Les pixels sources sont pris hors de `cache` dilaté de marge_mm (>= 6 mm : évite les bords
    d'ombre / de pièce). Rend une copie float32 de img (0..255)."""
    a = np.asarray(img, np.float32).copy()
    if a.max() <= 1.0: a = a * 255
    c = np.asarray(cache, bool)
    if not c.any(): return a
    H, W = c.shape; rng = np.random.default_rng(graine + 9100)
    mpx = max(1, int(round(marge_mm * ppm / 1000.0))); R = max(2, int(round(rayon_mm * ppm / 1000.0)))
    vis = ~ndimage.binary_dilation(c, iterations=mpx)
    if not vis.any(): return a
    _, (iy, ix) = ndimage.distance_transform_edt(~vis, return_indices=True)   # pixel visible le plus proche
    ys, xs = np.nonzero(c)
    ty = np.clip(ys + rng.integers(-R, R + 1, len(ys)), 0, H - 1); tx = np.clip(xs + rng.integers(-R, R + 1, len(xs)), 0, W - 1)
    sy = iy[ty, tx]; sx = ix[ty, tx]                                        # cible tombée dans le cache : visible le plus proche
    a[ys, xs] = a[sy, sx]
    return a


def masque_depuis_reference(img_redressee, couleur_peinture=None, ppm=1700, cache=None, marge_mm=6):
    """Sépare peinture / rouille (k-moyennes à 3 classes sur luminance, saturation, chaleur ; la classe la plus
    claire, ou la plus proche de couleur_peinture (RGB 0..255), est la peinture, le reste est rouille), nettoyé (ouverture ~3 px à 1700 px/m : les filets de rouille fins sont retirés ; ppm = densité de l'image).
    Rend (masque float32 0..1, 1 = rouille ; dict(peinture=(r,g,b), rouille=(r,g,b), taux=%)) couleurs médianes mesurées.
    cache = bool H x W optionnel (pièces / hublot / charnières présentes dans le quad) : ces zones sont REBOUCHÉES avant
    la classification par des pixels visibles tirés au hasard dans le voisinage (reboucher_aleatoire, marge_mm=6 mm minimum
    hors cache), PAS par un aplat : un aplat ou une pièce sombre laissée dans le quad forme une fausse classe (porte
    43,8 % de « rouille », bandeau 79,7 % mesurés). Sans cache : comportement inchangé."""
    from scipy.cluster.vq import kmeans2
    a = np.asarray(img_redressee, np.float32)
    if a.max() <= 1.0: a = a * 255
    if cache is not None: a = reboucher_aleatoire(a, cache, ppm=ppm, marge_mm=marge_mm)
    H, W = a.shape[:2]
    mx = a.max(-1); mn = a.min(-1)
    Y = Ylin(a / 255.0); S = (mx - mn) / np.maximum(mx, 1.0); warm = (a[..., 0] - a[..., 2]) / 255.0
    F = np.stack([blur(Y, 1.0), blur(S, 1.0), blur(warm, 1.0)], -1).reshape(-1, 3)
    sd = F.std(0) + 1e-6; Fw = F / sd
    step = max(1, int(np.sqrt(len(F) / 60000)))
    q = np.quantile(F[:, 0], [0.15, 0.5, 0.85])
    init = np.stack([F[np.abs(F[:, 0] - v).argmin()] / sd for v in q])
    cen, _ = kmeans2(Fw[::step], init, minit="matrix", iter=20)
    lab = ((Fw[:, None, :] - cen[None]) ** 2).sum(-1).argmin(1).reshape(H, W)
    med = [np.median(a[lab == c], 0) if (lab == c).any() else np.zeros(3) for c in range(3)]
    if couleur_peinture is not None:
        cp = np.argmin([np.linalg.norm(m - np.asarray(couleur_peinture, float)) for m in med])
    else:
        cp = int(np.argmax([Ylin(m / 255.0) for m in med]))
    rouille = lab != cp
    n = max(3, int(round(min(H, W) / 150.0))) | 1
    rouille = ndimage.median_filter(rouille, size=n)
    rouille = ndimage.binary_opening(rouille, iterations=max(1, int(round(3 * ppm / PPM_REF))))   # retire les filets (coulures fines, ~6 mm)
    rouille = ndimage.binary_closing(rouille, iterations=1)
    lab2, nl = ndimage.label(rouille); taille = np.bincount(lab2.ravel())
    petits = np.flatnonzero(taille < 12); petits = petits[petits > 0]
    rouille[np.isin(lab2, petits)] = False
    rouille = ndimage.binary_fill_holes(rouille) | rouille
    m = np.clip(blur(rouille.astype(np.float32), 0.8), 0, 1)
    coul = dict(peinture=tuple(int(x) for x in np.median(a[~rouille], 0)) if (~rouille).any() else None,
                rouille=tuple(int(x) for x in np.median(a[rouille], 0)) if rouille.any() else None, taux=_taux(rouille))
    return m.astype(np.float32), coul


# ---------------------------------------------------------------- 2b. masque procédural
def masque_procedural(larg_px, haut_px, ppm, taux=0.35, biais_bas=0.6, biais_bords=0.3, graine=0):
    """Repli sans photo : taches de bruit basse fréquence, plus denses en bas et aux bords, lobes de peinture qui
    pendent en bas (logique m35 : bord = min de demi-lobes de 10-15 cm, passe-bas, 3 bruits ajoutés). Rend float32,
    1 = rouille, part rouille = taux (seuil par quantile)."""
    rng = np.random.default_rng(graine + 3600); k = ppm / PPM_REF
    H, W = int(haut_px), int(larg_px)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dfb = (H - 1 - yy)
    HP = min(0.08 * ppm, 0.37 * H)                                   # hauteur max de la bande basse (px)
    bord = np.full(W, HP, np.float32); uu = np.arange(W); u = -0.06 * ppm
    while u < W + 0.06 * ppm:
        wl = rng.uniform(0.10, 0.15) * ppm; c0 = u + wl / 2; prof = rng.uniform(0.75, 0.95) * HP
        t = np.clip(1 - ((uu - c0) / (wl / 2)) ** 2, 0, 1)
        bord = np.where(np.abs(uu - c0) <= wl / 2, np.minimum(bord, HP * rng.uniform(0.85, 1.12) - prof * t ** 0.3), bord)
        u += wl * rng.uniform(0.82, 0.95)
    bord = blur(bord[None, :], 0.1, 10.0 * k)[0]
    for amp, sg in ((0.025 * min(H, 0.215 * ppm), 60 * k), (4.0 * k, 4 * k), (6.0 * k, 14 * k)):
        bord = bord + amp * norm(blur(rng.standard_normal((1, W)).astype(np.float32), 0.1, sg)[0])
    sd = dfb - bord[None, :]
    lobes = np.clip(-sd / (8 * k) + 0.5, 0, 1)                       # 1 sous le bord de peinture
    edge = np.exp(-np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, dfb)) / (0.02 * ppm))
    lf = _bruit(rng, (H, W), 0.045 * ppm) + 0.6 * _bruit(rng, (H, W), 0.012 * ppm) + 0.3 * _bruit(rng, (H, W), 0.003 * ppm)
    champ = 1.2 * lf + 3.0 * biais_bas * lobes + 1.0 * biais_bas * (yy / max(H - 1, 1)) ** 2 + 2.0 * biais_bords * edge
    taux = float(np.clip(taux, 0.001, 0.999))
    q = np.quantile(champ, 1 - taux)
    m = np.clip((champ - q) / 0.15 + 0.5, 0, 1)
    d = ndimage.binary_opening(m > 0.5, iterations=1)
    return np.clip(blur(d.astype(np.float32), 0.7), 0, 1).astype(np.float32)


# ---------------------------------------------------------------- 3. écailler
def ecailler(masque, ppm, graine=0, fin_mm=3, moyen_mm=8):
    """Logique m44 : distance signée au bord du masque re-seuillée cellule par cellule (Voronoi fin fin_mm et moyen
    moyen_mm ; seuil = distance au germe + 0,71*moyen*tirage + 1,2*fin*tirage) -> bord en éclats ; éclats isolés de
    rouille dans la peinture (p=0,05, décroissance 8 px) ; îlots de peinture dans la rouille ; ouverture morphologique ;
    liseré sombre ; halo ; craquelures (arêtes Voronoi 12 px, une sur deux, à < 12 px du bord) ; piqûres 140/m2
    (r 1,8-4 px, courte coulure). Les px valent pour 1700 px/m, convertis via ppm.
    Rend dict(masque, lisere, halo, craquelures, piqures, eclats) : float32 0..1 de la forme du masque."""
    rng = np.random.default_rng(graine + 4400); k = ppm / PPM_REF
    m0 = np.asarray(masque, np.float32); d0 = m0 > 0.5; H, W = d0.shape
    vide = np.zeros((H, W), np.float32)
    if not d0.any() or d0.all():
        return dict(masque=d0.astype(np.float32), lisere=vide, halo=vide, craquelures=vide, piqures=vide, eclats=vide)
    s_fin = max(2.0, fin_mm * ppm / 1000.0); s_moy = max(1.5 * s_fin, moyen_mm * ppm / 1000.0)
    amp_moy, amp_fin = 0.71 * s_moy, 1.2 * s_fin
    bruit = lambda sy, sx=None: _bruit(rng, (H, W), sy, sx)
    sd = _sdist(d0)
    # 1. bord polygonal cellule par cellule
    iF, _, _, pF = _voronoi(H, W, s_fin, rng); iM, _, _, _ = _voronoi(H, W, s_moy, rng)
    py = np.clip(pF[:, 0].round().astype(int), 0, H - 1); px = np.clip(pF[:, 1].round().astype(int), 0, W - 1)
    sd_germe = sd[py, px][iF]
    vM = rng.uniform(-0.5, 0.5, iM.max() + 1)[iM]; vF = rng.uniform(-0.5, 0.5, iF.max() + 1)[iF]
    f = sd_germe + amp_moy * vM + amp_fin * vF
    # 2. éclats isolés / îlots de peinture
    u = rng.uniform(0, 1, iF.max() + 1)[iF]
    eclat = (sd_germe < 0) & (u < 0.05 * np.exp(sd_germe / (8.0 * k)))
    ilot = (sd_germe > 0) & (u < 0.05 * np.exp(-sd_germe / (10.0 * k)))
    d1 = ((f > 0) | eclat) & ~ilot
    d1 = ndimage.binary_opening(d1, iterations=1)
    d1f = d1.astype(np.float32); sd1 = _sdist(d1)
    # 3. craquelures, liseré, halo
    iC, _, eC, _ = _voronoi(H, W, 12.0 * k, rng)
    garde = rng.uniform(0, 1, iC.max() + 1)[iC] < 0.5
    L = 6.0 * k
    craq = (np.clip(1.4 - eC / (0.9 * k), 0, 1) * garde * np.exp(np.minimum(sd1, 0) / L) * (sd1 < -1.5 * k) * (sd1 > -12 * k)
            * np.clip(0.6 + 0.6 * bruit(20 * k), 0, 1)).astype(np.float32)
    lisere = (np.clip(1 - np.abs(sd1 + 1.5 * k) / (1.5 * k), 0, 1) * (sd1 < 0)).astype(np.float32)
    dm = blur(d1f, 5 * k, 5 * k)
    halo = (np.clip(dm * 1.6, 0, 1) * (1 - np.clip(d1f, 0, 1)) * np.clip(0.5 + 0.5 * bruit(10 * k), 0, 1)).astype(np.float32)
    # 4. piqûres (140/m2) avec petite coulure vers le bas
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); piq = np.zeros((H, W), np.float32)
    n_piq = int(140 * H * W / ppm ** 2)
    for _ in range(n_piq):
        X, Y_ = rng.uniform(0, W), rng.uniform(0, H)
        if d1[int(Y_), int(X)] or sd1[int(Y_), int(X)] < -40 * k: continue
        r = max(0.8, rng.uniform(1.8, 4.0) * k); Lc = max(4.0, rng.uniform(15, 70) * k); w8 = 8 * k + 1
        x0, x1, y0, y1 = int(max(0, X - w8)), int(min(W, X + w8 + 1)), int(max(0, Y_ - w8)), int(min(H, Y_ + Lc + 2))
        if x1 <= x0 or y1 <= y0: continue
        sy, sx = yy[y0:y1, x0:x1], xx[y0:y1, x0:x1]
        tache = np.clip(1.5 - np.hypot(sx - X, sy - Y_) / r, 0, 1)
        t = (sy - Y_) / Lc
        trait = np.exp(-((sx - X) / (0.45 * r * (1 - 0.6 * np.clip(t, 0, 1)) + 0.4)) ** 2) * np.clip(1 - t, 0, 1) * (t > 0) * 0.55
        piq[y0:y1, x0:x1] = np.maximum(piq[y0:y1, x0:x1], np.maximum(tache, trait))
    piq *= (~d1)
    return dict(masque=d1f, lisere=lisere, halo=halo, craquelures=craq, piqures=piq, eclats=(eclat & d1 & ~d0).astype(np.float32))


# ---------------------------------------------------------------- 4. coulures
def coulures(masque, ppm, n=(7, 9), depuis="haut", graine=0, sources=None):
    """Traînées de coulure 0..1 (hors rouille). n = (min, max) de traînées ; depuis = "haut" ou "bas" (bord d'où elles
    partent) ; sources = liste optionnelle de segments (x0, x1, y) en px d'où partent 2 traînées chacune (bas d'un
    hublot, d'une plaque, d'un rivet). Logique m35 : profil gaussien en x, largeur 11-22,5 px qui s'effile de 65 %,
    longueur 0,30-0,80 de la hauteur, ondulation 5 px ; cartes 1700 px/m.
    n=None : ne rien ajouter (rend des zéros) : à utiliser quand l'albédo photo porte déjà les coulures (sinon 7-9
    traînées grises aléatoires s'ajoutent par-dessus). Équivalent côté cartes() : coul=None. Avec `sources`, n est ignoré."""
    rng = np.random.default_rng(graine + 7700); k = ppm / PPM_REF
    m = np.asarray(masque, np.float32); H, W = m.shape
    if n is None and not sources: return np.zeros((H, W), np.float32)
    bas = (depuis == "bas")
    coul = np.zeros((H, W), np.float32)
    streaks = []
    if sources:
        for (x0, x1, y) in sources:
            for _ in range(2):
                streaks.append((rng.uniform(min(x0, x1), max(x0, x1)), (H - 1 - y) if bas else y,
                                rng.uniform(11.0, 22.5) * k, rng.uniform(0.25, 0.55) * H))
    else:
        for _ in range(int(rng.integers(n[0], n[1] + 1))):
            streaks.append((rng.uniform(0.04, 0.96) * W, 0.0, rng.uniform(11.0, 22.5) * k, rng.uniform(0.30, 0.80) * H))
    ys = np.arange(H, dtype=np.float32)[:, None]
    for xc, y0, larg, Lg in streaks:
        half = int(larg + 25 * k) + 2
        xa, xb = int(max(0, xc - half)), int(min(W, xc + half + 1))
        if xb <= xa: continue
        xs = np.arange(xa, xb, dtype=np.float32)[None, :]
        t = (ys - y0) / max(Lg, 1.0)
        cx = xc + 5.0 * k * norm(blur(rng.standard_normal((H, 1)).astype(np.float32), 40 * k, 0.1))
        lw = larg / 2 * (1 - 0.65 * np.clip(t, 0, 1)) * (1 + 0.15 * norm(blur(rng.standard_normal((H, 1)).astype(np.float32), 25 * k, 0.1)))
        prof = np.exp(-((xs - cx) / np.maximum(lw, 1)) ** 2) * np.clip(1.15 - np.clip(t, 0, 1.3), 0, 1) ** 0.7 * (t >= 0)
        coul[:, xa:xb] = np.maximum(coul[:, xa:xb], prof)
    if bas: coul = coul[::-1]
    return (np.clip(coul, 0, 1) * (1 - np.clip(m, 0, 1))).astype(np.float32)


# ---------------------------------------------------------------- 5. cartes
def cartes(masque_ecaille, coul, albedo_peinture, ppm, palette_rouille=None, graine=0, y_rouille=None, rouille_photo=False):
    """Assemble les 4 cartes. masque_ecaille = dict de ecailler() ; coul = carte de coulures (0..1, ou None) ;
    albedo_peinture = couleur sRGB (r,g,b) OU image (RGB 0..255 : la rouille y est rebouchée par la peinture voisine) ;
    palette_rouille = dict optionnel (profond, rouge, moyen, gris, coulure : tuples sRGB) sinon PALETTE_M43.
    Rend dict albedo (uint8 sRGB), rugosite (uint8), hauteur (uint16 ; 0,5 = peinture, rouille ~0,44, croûte 0,45-0,56,
    bord +0,03, craquelure -0,03, piqûre -0,04), masque (uint8 RGB : R rouille, G croûte, B coulures).
    coul=None : aucune coulure ajoutée (albédo photo qui les porte déjà ; voir coulures(n=None)).
    y_rouille=None : luminance de la rouille plafonnée à 0,36 x peinture (Y_REL 0,10-0,26), défaut inchangé. Si donné
    (luminance RELATIVE à la peinture, mesurée sur la photo : Ylin(rouille)/Ylin(peinture), ex. 0,39) : la luminance
    relative est recalée pour que sa médiane sur la rouille vaille y_rouille (variations gardées) et le plafond devient
    1,5 x y_rouille. rouille_photo=True (albedo_peinture = image) : sous le masque de rouille, l'albédo reprend les
    pixels de la photo (couleur et luminance mesurées) au lieu de la palette."""
    E = masque_ecaille; m = np.asarray(E["masque"], np.float32); H, W = m.shape
    rng = np.random.default_rng(graine + 5500); k = ppm / PPM_REF
    pal = dict(PALETTE_M43); pal.update(palette_rouille or {})
    bruit = lambda sy, sx=None: _bruit(rng, (H, W), sy, sx)
    d = m > 0.5
    coul = np.zeros((H, W), np.float32) if coul is None else np.asarray(coul, np.float32)
    if coul.shape != (H, W): coul = np.asarray(Image.fromarray(coul, mode="F").resize((W, H), Image.BILINEAR))
    # peinture : couleur unie nuancée ou photo rebouchée sous la rouille
    ap = np.asarray(albedo_peinture, np.float32)
    ok = ~ndimage.binary_dilation(d, iterations=max(1, int(round(4 * k))))
    if ap.ndim == 1:
        base = lin(ap)[None, None, :]
        peinture = base * (1 + 0.10 * (0.6 * bruit(45 * k) + 0.35 * bruit(8 * k) + 0.25 * bruit(1.5 * k)))[..., None]
        yp = float(Ylin(base[0, 0]))
    else:
        if ap.shape[:2] != (H, W): ap = np.asarray(Image.fromarray(ap.astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32)
        old = lin(ap)
        if ok.mean() < 0.02:
            peinture = np.broadcast_to(np.median(old.reshape(-1, 3), 0), old.shape).copy(); yp = float(Ylin(peinture[0, 0]))
        else:
            okf = ok.astype(np.float32); den = np.maximum(blur(okf, 14 * k), 1e-3)
            bouche = np.stack([blur(old[..., c] * okf, 14 * k) / den for c in range(3)], -1)
            wp = np.clip(blur((~ok).astype(np.float32), 0.8 * k), 0, 1)[..., None]
            peinture = old * (1 - wp) + bouche * wp; yp = float(np.median(Ylin(old)[ok]))
    # croûte profonde : plaques larges, plus probables au centre des taches et en bas (m35 : plus de croûte en bas)
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    sd_in = ndimage.distance_transform_edt(d).astype(np.float32)
    champ = 0.9 * bruit(18 * k, 14 * k) + 0.5 * bruit(5 * k) + 0.9 * np.clip(sd_in / (25 * k), 0, 1) + 0.8 * yy / max(H - 1, 1)
    if d.any():
        q = np.quantile(champ[d], 1 - CROUTE_PART)
        croute = np.clip(blur(((champ > q) & d).astype(np.float32), 0.7 * k), 0, 1) * d
    else:
        croute = np.zeros((H, W), np.float32)
    Gn = (croute > 0.5); Rn = d & ~Gn
    # rouille : famille de bruns sombres (recette m43), luminance relative à la peinture
    eca = norm(0.6 * bruit(1.5 * k) + 0.6 * bruit(6 * k) + 0.5 * bruit(25 * k))
    prof = 0.70 * blur(croute, 3 * k) + 0.22 * bruit(18 * k, 14 * k) + 0.16 * bruit(4 * k) + 0.10 * np.clip(eca, -2, 2)
    yrel = np.interp(prof, *Y_REL).astype(np.float32) * (1 + 0.10 * bruit(1.2 * k) + 0.08 * np.clip(eca, -2, 2))
    w_rouge = np.clip(0.5 + 0.5 * bruit(9 * k), 0, 1)[..., None]; w_gris = np.clip(0.30 + 0.5 * bruit(25 * k), 0, 0.8)[..., None]
    w_prof = np.clip((prof - 0.35) / 0.5, 0, 1)[..., None]
    ch = chroma(pal["moyen"]) * (1 - w_rouge) + chroma(pal["rouge"]) * w_rouge
    ch = ch * (1 - w_gris) + chroma(pal["gris"]) * w_gris
    ch = ch * (1 - 0.6 * w_prof) + chroma(pal["profond"]) * 0.6 * w_prof
    if y_rouille is None:
        ymax = 0.36
    else:
        med = float(np.median(yrel[d])) if d.any() else float(np.median(yrel))
        yrel = yrel * (float(y_rouille) / max(med, 1e-6)); ymax = 1.5 * float(y_rouille)
    sombre = ch / Ylin(ch)[..., None] * (np.clip(yrel, 0.07, ymax) * yp)[..., None]
    if rouille_photo and ap.ndim != 1: sombre = old
    deg2 = np.clip(blur(m, 0.6 * k), 0, 1)
    alb = peinture * (1 - deg2[..., None]) + sombre * deg2[..., None]
    halo = (np.asarray(E["halo"], np.float32) * A_HALO * (1 - deg2))[..., None]
    alb = alb * (1 - halo) + halo * chroma(pal["gris"]) * 0.30 * yp
    ac = (A_COULURE * np.clip((blur(coul, 1.5 * k) - 0.25) / 0.5, 0, 1) * (1 - deg2))[..., None]
    alb = alb * (1 - ac) + ac * chroma(pal["coulure"]) * Y_COULURE * yp
    craq = np.asarray(E["craquelures"], np.float32); lis = np.asarray(E["lisere"], np.float32); piq = np.asarray(E["piqures"], np.float32)
    fonce = chroma(pal["profond"]) * 0.16 * yp
    for kk, a in ((craq, A_CRAQ), (lis, A_LISERE), (piq, A_PIQ)):
        w = (a * kk)[..., None]; alb = alb * (1 - w) + w * fonce
    # rugosité et hauteur
    rug = np.where(d, 0.80 + 0.04 * bruit(4 * k), 0.36 + 0.05 * bruit(30 * k))
    rug = np.where(Gn, 0.85, rug)
    rug = np.clip(rug + 0.25 * craq + 0.30 * piq, 0.25, 0.9)
    bl = blur(m, 1.5 * k); bdr = np.clip(bl * (1 - bl) * 4, 0, 1)
    hro = 0.44 + 0.02 * bruit(1.5 * k) + 0.02 * np.clip(eca, -2, 2)
    hcr = np.where(sd_in < 4 * k, 0.56, 0.45) + 0.04 * bruit(3 * k)
    h = np.where(Gn, hcr, np.where(d, hro, 0.5 + 0.004 * bruit(2 * k)))
    h = np.clip(h + 0.03 * bdr + 0.03 * lis - 0.03 * craq - 0.04 * piq, 0, 1)
    masque_rgb = np.stack([Rn * 255, Gn * 255, np.clip(coul, 0, 1) * 255], -1)
    return dict(albedo=(srgb(alb) * 255 + 0.5).astype(np.uint8), rugosite=(np.clip(rug, 0, 1) * 255 + 0.5).astype(np.uint8),
                hauteur=(h * 65535).astype(np.uint16), masque=masque_rgb.astype(np.uint8))


# ---------------------------------------------------------------- 6. sorties
def ecrire(cartes, dossier, nom):
    """Écrit <nom>_albedo.png, _rugosite.png, _hauteur.png (16 bits), _masque.png dans dossier ; rend dict nom_carte -> chemin."""
    os.makedirs(dossier, exist_ok=True); out = {}
    for cle in ("albedo", "rugosite", "hauteur", "masque"):
        p = os.path.join(dossier, "%s_%s.png" % (nom, cle))
        Image.fromarray(cartes[cle]).save(p); out[cle] = p
    return out


def planche(cartes, chemin_png):
    """Planche de contrôle 2x2 : albedo | rugosité / hauteur | masque RGB (chaque vignette 640 px de large)."""
    a = cartes["albedo"]; H, W = a.shape[:2]; tw = 640; th = max(1, int(round(H * tw / W)))
    vig = lambda arr: Image.fromarray(arr).convert("RGB").resize((tw, th), Image.LANCZOS)
    tuiles = [vig(a), vig(cartes["rugosite"]), vig((cartes["hauteur"] >> 8).astype(np.uint8)), vig(cartes["masque"])]
    pl = Image.new("RGB", (2 * tw + 6, 2 * th + 6), (255, 0, 255))
    for i, t in enumerate(tuiles): pl.paste(t, ((i % 2) * (tw + 6), (i // 2) * (th + 6)))
    os.makedirs(os.path.dirname(os.path.abspath(chemin_png)), exist_ok=True)
    pl.save(chemin_png); return chemin_png
