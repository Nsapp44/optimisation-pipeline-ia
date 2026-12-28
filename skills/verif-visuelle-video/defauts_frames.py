"""Detecteur de frames defectueuses dans un dossier de rendus (PNG/JPG, sous-dossiers = plans).

Usage :
  python.exe -I verif_video.py DOSSIER_FRAMES --out SORTIE
  (ou : python.exe -I defauts_frames.py DOSSIER_FRAMES --out SORTIE)

Alertes (indices a confirmer a l'oeil sur planche_alertes.jpg) :
  image_noire    : image globalement noire (lum moyenne < 0.05 ou > 50 % de pixels < 0.03)
  saut_lum       : saut de luminosite moyenne entre frames consecutives (> max(0.05, 4x mediane du plan))
  taches_sombres : zones sombres qui apparaissent DANS les pieces claires (tuiles) par rapport aux frames
                   voisines du meme plan (faces manquantes, interieur creux, parois noires, gravure cassee)
  trou           : numero de frame manquant dans la suite
Sorties : alertes.json, mesures.csv, planche_alertes.jpg (zones suspectes en rouge), courbes.png.
Code retour : 0 = aucune alerte, 1 = alertes.
"""
import argparse, csv, json, os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

AW, AH = 540, 960                 # resolution d'analyse
SEUIL_CLAIR = 0.55               # pieces claires (tuiles PLA blanc) ; sombre = tout le reste DANS les pieces
SAUT_MIN, SAUT_REL, ABS_MIN = 0.06, 0.8, 0.15   # taches_sombres : sp - ref > max(SAUT_MIN, SAUT_REL*ref) et sp > ABS_MIN
FEN = (4, 12)                     # fenetres de reference : frames f-12..f-4 et f+4..f+12
MIN_PIECE = 0.01                  # part d'image minimale occupee par les pieces claires


def police(t):
    try:
        return ImageFont.truetype("arial.ttf", t)
    except OSError:
        return ImageFont.load_default()


def lister(dossier):
    out = []
    for r, _, fs in os.walk(dossier):
        for n in fs:
            m = re.search(r"(\d+)\.(png|jpe?g)$", n, re.I)
            if m:
                plan = os.path.relpath(r, dossier).replace("\\", "/")
                out.append((int(m.group(1)), plan, os.path.join(r, n)))
    return sorted(out)


def luma(p):
    im = Image.open(p).convert("RGB").resize((AW, AH), Image.BILINEAR)
    a = np.asarray(im, dtype=np.float32) / 255.0
    return a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32), im


def mesurer(p):
    L, im = luma(p)
    clair = L > SEUIL_CLAIR
    pieces = nd.binary_fill_holes(nd.binary_closing(clair, structure=np.ones((5, 5)), iterations=2))
    lab, n = nd.label(pieces)
    if n:
        tailles = np.asarray(nd.sum(pieces, lab, range(1, n + 1)))
        garde = np.isin(lab, 1 + np.flatnonzero(tailles >= 0.002 * L.size))
    else:
        garde = pieces
    garde = nd.binary_erosion(garde, iterations=3)   # sans le liseré anti-aliasé du contour
    sombre = garde & ~clair
    aire = int(garde.sum())
    return dict(lum=float(L.mean()), noir=float((L < 0.03).mean()), aire_pieces=aire / L.size,
                sombre_pieces=float(sombre.sum()) / aire if aire else 0.0), sombre, im


def reference(vals, plans, i):
    """Max des medianes des fenetres arriere et avant du meme plan (None si aucune n'a 4 frames).
    Le max evite les fausses alertes sur une montee progressive (zoom, lettres qui apparaissent)."""
    refs = []
    for sens in (-1, 1):
        idx = [i + sens * k for k in range(FEN[0], FEN[1] + 1)]
        v = [vals[j] for j in idx if 0 <= j < len(vals) and plans[j] == plans[i]]
        if len(v) >= 4:
            refs.append(float(np.median(v)))
    return max(refs) if refs else None


def plages(fs):
    r, d = [], fs[0]
    for a, b in zip(fs, fs[1:] + [None]):
        if b != a + 1:
            r.append("f%d" % d if d == a else "f%d-%d" % (d, a))
            d = b
    return ", ".join(r)


def analyser(dossier, out, max_planche=36):
    os.makedirs(out, exist_ok=True)
    fr = lister(dossier)
    if not fr:
        print("aucune frame dans", dossier)
        return 2
    M, masques = [], {}
    for f, plan, p in fr:
        m, sombre, _ = mesurer(p)
        m.update(f=f, plan=plan, fichier=p)
        M.append(m)
        masques[f] = sombre
    nums = [m["f"] for m in M]
    plans = [m["plan"] for m in M]
    lum = [m["lum"] for m in M]
    sp = [m["sombre_pieces"] for m in M]
    al = []
    for a, b in zip(nums, nums[1:]):
        if b - a > 1:
            al.append(dict(f=a + 1, type="trou", detail="frames %d-%d absentes" % (a + 1, b - 1)))
    dl = {}
    for i in range(1, len(M)):
        if plans[i] == plans[i - 1]:
            dl.setdefault(plans[i], []).append(abs(lum[i] - lum[i - 1]))
    for i, m in enumerate(M):
        if m["lum"] < 0.05 or m["noir"] > 0.5:
            al.append(dict(f=m["f"], type="image_noire", detail="lum %.3f, noir %.0f %%" % (m["lum"], 100 * m["noir"])))
        if i and nums[i] - nums[i - 1] == 1:
            d = abs(lum[i] - lum[i - 1])
            s = max(0.05, 4 * float(np.median(dl.get(plans[i], [0.0]))))
            if d > s:
                coupe = plans[i] != plans[i - 1]
                al.append(dict(f=m["f"], type="saut_lum", info=coupe,
                               detail="%+.3f (seuil %.3f)%s" % (lum[i] - lum[i - 1], s, " changement de plan" if coupe else "")))
        ref = reference(sp, plans, i)
        if m["aire_pieces"] >= MIN_PIECE and ref is not None and sp[i] - ref > max(SAUT_MIN, SAUT_REL * ref) and sp[i] > ABS_MIN:
            al.append(dict(f=m["f"], type="taches_sombres",
                           detail="%.1f %% des pieces sombres (voisines %.1f %%)" % (100 * sp[i], 100 * ref)))
    al.sort(key=lambda a: (a["f"], a["type"]))
    vraies = [a for a in al if not a.get("info")]
    with open(os.path.join(out, "mesures.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["f", "plan", "lum", "noir", "aire_pieces", "sombre_pieces", "fichier"])
        w.writeheader()
        w.writerows(M)
    with open(os.path.join(out, "alertes.json"), "w", encoding="utf-8") as fh:
        json.dump(dict(dossier=dossier, n_frames=len(M), alertes=al), fh, indent=1, ensure_ascii=False)
    courbes(M, vraies, os.path.join(out, "courbes.png"))
    fa = sorted({a["f"] for a in vraies if a["type"] != "trou"})
    if fa:
        planche_alertes(M, masques, vraies, fa[:max_planche], os.path.join(out, "planche_alertes.jpg"))
    print("%d frames (f%d-%d), %d alerte(s)%s" % (len(M), nums[0], nums[-1], len(vraies),
          "" if len(al) == len(vraies) else ", %d info" % (len(al) - len(vraies))))
    for t in ("image_noire", "trou", "saut_lum", "taches_sombres"):
        fs = sorted({a["f"] for a in vraies if a["type"] == t})
        if fs:
            print("  %-15s %s" % (t, plages(fs)))
    for a in al:
        if a.get("info"):
            print("  (info) f%d %s %s" % (a["f"], a["type"], a["detail"]))
    print("sorties :", out)
    return 1 if vraies else 0


def courbes(M, al, chemin):
    w, h, mg = 1200, 420, 40
    img = Image.new("RGB", (w, h), (24, 24, 24))
    d = ImageDraw.Draw(img)
    n = len(M)

    def x(i):
        return mg + (w - 2 * mg) * i / max(1, n - 1)
    fa = {a["f"] for a in al}
    for i, m in enumerate(M):
        if m["f"] in fa:
            d.line([(x(i), mg), (x(i), h - mg)], fill=(160, 0, 0), width=1)
        if i == 0 or m["plan"] != M[i - 1]["plan"]:
            d.line([(x(i), mg), (x(i), h - mg)], fill=(0, 160, 255), width=1)
            d.text((x(i) + 3, mg), "%s f%d" % (m["plan"], m["f"]), fill=(0, 160, 255), font=police(14))
    for cle, coul in (("lum", (230, 230, 230)), ("sombre_pieces", (255, 90, 60))):
        pts = [(x(i), h - mg - (h - 2 * mg) * min(1.0, m[cle])) for i, m in enumerate(M)]
        if len(pts) > 1:
            d.line(pts, fill=coul, width=2)
    d.text((mg, 8), "blanc : luminosite moyenne ; orange : part sombre des pieces ; rouge : alerte ; bleu : plan",
           fill=(220, 220, 220), font=police(16))
    img.save(chemin)


def planche_alertes(M, masques, al, fs, chemin, cols=6):
    tw, th = 270, 480
    par_f = {m["f"]: m for m in M}
    rows = (len(fs) + cols - 1) // cols
    img = Image.new("RGB", (cols * tw, rows * (th + 40) + 40), (20, 20, 20))
    d = ImageDraw.Draw(img)
    d.text((8, 8), "Frames en alerte (rouge = pixels sombres dans les pieces claires)", fill=(255, 255, 255), font=police(20))
    for k, f in enumerate(fs):
        _, im = luma(par_f[f]["fichier"])
        a = np.asarray(im).copy()
        msk = masques[f]
        a[msk] = (0.4 * a[msk] + 0.6 * np.array([255, 0, 0])).astype(np.uint8)
        x, y = (k % cols) * tw, 40 + (k // cols) * (th + 40)
        img.paste(Image.fromarray(a).resize((tw, th)), (x, y))
        d.rectangle([x, y, x + tw - 1, y + th - 1], outline=(255, 60, 60), width=3)
        typ = ",".join(sorted({b["type"] for b in al if b["f"] == f}))
        d.text((x + 4, y + th + 2), "f%d %s" % (f, par_f[f]["plan"]), fill=(255, 200, 200), font=police(15))
        d.text((x + 4, y + th + 20), typ, fill=(255, 120, 120), font=police(13))
    img.save(chemin, quality=88)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    return analyser(a.dossier, a.out)


if __name__ == "__main__":
    sys.exit(main())
