"""Verification visuelle + son d'une video (verticale 1080x1920) avant livraison.

Usage :
  python.exe -I verif_video.py DOSSIER_FRAMES --out DOSSIER   (frames : voir defauts_frames.py)
  python.exe -I verif_video.py VIDEO.mp4 --out DOSSIER [--voix voix.wav] [--plans "c0:1-45,..."]

Sort dans DOSSIER : rapport.json, planche_*.jpg (vignettes annotees par numero de frame, 1-based),
plein_*.jpg (images pleine resolution des frames cles et suspectes).
Les mesures sont des INDICES : chaque alerte se confirme a l'oeil sur les planches.
"""
import argparse, json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FFMPEG = os.environ.get("FFMPEG", "ffmpeg")
PLANS_DEFAUT = "c0:1-45,cao:46-120,zoom:121-165,c1:166-225,m1:226-285,revelation:286-330,photo:331-405,boucle:406-450"
# zone sure en pixels pleine resolution (gauche, droite, haut, bas)
ZONE_SURE = (140, 140, 220, 480)
W, H = 540, 960  # resolution d'analyse (moitie)

SEUILS = {
    "halo_orange": 0.02,      # part de pixels orange diffus (teinte 5-35 deg, sat 0.2-0.55)
    "rose": 0.01,             # part de pixels roses/magenta satures
    "hors_palette": 0.03,     # part de pixels satures ni orange ni rose (bleu, vert...)
    "sature": 0.02,           # part de pixels > 245 sur les 3 canaux (brule)
    "noir_releve": 35,        # percentile 2 de la luminance au-dessus = voile laiteux
    "pic_diff": 3.0,          # ecart image/image > 3x la mediane du plan = saut / flash
    "bruit_sombre": 4.0,      # ecart moyen image/image dans les zones sombres (scintillement grain)
    "bords_contours": 0.04,   # part de contours forts dans les bandes hors zone sure
    "boucle_diff": 12.0,      # ecart moyen premiere/derniere image (0-255)
    "coupe": 15.0,            # ecart image/image absolu = changement de plan / saut de camera
}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def infos(video):
    err = run([FFMPEG, "-hide_banner", "-i", video]).stderr
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    duree = int(d[1]) * 3600 + int(d[2]) * 60 + float(d[3]) if d else None
    v = re.search(r"Video:.*?(\d{3,5})x(\d{3,5}).*?([\d.]+) fps", err)
    return {"duree_s": duree, "largeur": int(v[1]) if v else None, "hauteur": int(v[2]) if v else None,
            "fps": float(v[3]) if v else None, "audio": "Audio:" in err}


def parse_plans(s):
    plans = []
    for p in s.split(","):
        nom, r = p.split(":")
        a, b = r.split("-")
        plans.append((nom.strip(), int(a), int(b)))
    return plans


def plan_de(f, plans):
    for nom, a, b in plans:
        if a <= f <= b:
            return nom
    return "?"


def hsv(rgb):
    x = rgb.astype(np.float32) / 255.0
    mx, mn = x.max(-1), x.min(-1)
    d = mx - mn
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0)
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    h = np.zeros_like(mx)
    m = d > 1e-6
    hr = ((g - b) / np.maximum(d, 1e-6)) % 6
    hg = (b - r) / np.maximum(d, 1e-6) + 2
    hb = (r - g) / np.maximum(d, 1e-6) + 4
    h = np.where(mx == r, hr, np.where(mx == g, hg, hb)) * 60
    h = np.where(m, h, 0)
    return h, s, mx


def mesures_image(rgb):
    h, s, v = hsv(rgb)
    n = rgb.shape[0] * rgb.shape[1]
    lum = rgb.astype(np.float32) @ np.array([0.299, 0.587, 0.114], np.float32)
    orange = (h >= 5) & (h <= 35)
    rose = ((h >= 300) | (h < 5)) & (s > 0.3) & (v > 0.3)
    halo = orange & (s >= 0.2) & (s < 0.55) & (v > 0.25)
    vif = orange & (s >= 0.55) & (v > 0.4)
    autre = ~orange & ~rose & (s > 0.35) & (v > 0.3)
    sature = (rgb > 245).all(-1)
    # contours forts dans les bandes hors zone sure
    gx = np.abs(np.diff(lum, axis=1))[:-1, :]
    gy = np.abs(np.diff(lum, axis=0))[:, :-1]
    fort = (gx + gy) > 60
    k = W / 1080
    gL, gR, gT, gB = (int(z * k) for z in ZONE_SURE)
    bande = np.zeros_like(fort)
    bande[:, :gL] = True; bande[:, -gR:] = True; bande[:gT, :] = True; bande[-gB:, :] = True
    return {
        "halo_orange": float(halo.sum() / n), "orange_vif": float(vif.sum() / n),
        "rose": float(rose.sum() / n), "hors_palette": float(autre.sum() / n),
        "sature": float(sature.sum() / n), "p2_lum": float(np.percentile(lum, 2)),
        "lum_moy": float(lum.mean()), "bords_contours": float((fort & bande).sum() / max(bande.sum(), 1)),
    }, lum


def lire_images(video):
    cmd = [FFMPEG, "-v", "error", "-i", video, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    taille = W * H * 3
    while True:
        buf = p.stdout.read(taille)
        if len(buf) < taille:
            break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    p.wait()


def audio(video, voix):
    res = {}
    err = run([FFMPEG, "-hide_banner", "-nostats", "-i", video, "-af", "ebur128=peak=true,volumedetect,silencedetect=n=-45dB:d=0.7",
               "-f", "null", "-"]).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    res["lufs_integre"] = float(m[-1]) if m else None
    m = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", err)
    res["true_peak_dbfs"] = float(m[-1]) if m else None
    m = re.search(r"max_volume: (-?[\d.]+) dB", err)
    res["max_volume_db"] = float(m[1]) if m else None
    res["silences_s"] = [(float(a), float(b)) for a, b in zip(re.findall(r"silence_start: ([\d.]+)", err),
                                                              re.findall(r"silence_end: ([\d.]+)", err))]
    res["lufs_ok"] = res["lufs_integre"] is not None and -17 <= res["lufs_integre"] <= -14
    res["crete_ok"] = res["true_peak_dbfs"] is not None and res["true_peak_dbfs"] < -1
    if voix:
        e = run([FFMPEG, "-hide_banner", "-nostats", "-i", voix, "-af", "silencedetect=n=-40dB:d=0.25", "-f", "null", "-"]).stderr
        d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e)
        dur = int(d[1]) * 3600 + int(d[2]) * 60 + float(d[3])
        st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", e)]
        en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]
        if len(en) < len(st):
            en.append(dur)
        sil = sum(b - a for a, b in zip(st, en))
        res["voix_parole_s"] = round(dur - sil, 2)
    return res


def police(t):
    try:
        return ImageFont.truetype("arial.ttf", t)
    except OSError:
        return ImageFont.load_default()


def planche(vignettes, titre, chemin, cols=6):
    tw, th = 180, 320
    rows = (len(vignettes) + cols - 1) // cols
    img = Image.new("RGB", (cols * tw, rows * (th + 22) + 40), (20, 20, 20))
    d = ImageDraw.Draw(img)
    d.text((8, 8), titre, fill=(255, 255, 255), font=police(20))
    k = tw / 1080
    for i, (f, plan, arr, alerte) in enumerate(vignettes):
        x, y = (i % cols) * tw, 40 + (i // cols) * (th + 22)
        im = Image.fromarray(arr).resize((tw, th))
        dd = ImageDraw.Draw(im)
        L, R, T, B = (z * k for z in ZONE_SURE)
        dd.rectangle([L, T, tw - R, th - B], outline=(0, 200, 255))  # zone sure
        img.paste(im, (x, y))
        coul = (255, 60, 60) if alerte else (200, 200, 200)
        if alerte:
            d.rectangle([x, y, x + tw - 1, y + th - 1], outline=coul, width=3)
        d.text((x + 4, y + th + 2), f"f{f} {plan}" + (" !" if alerte else ""), fill=coul, font=police(15))
    img.save(chemin, quality=88)


def main():
    if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]):   # dossier de frames -> detecteur de defauts
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import defauts_frames
        sys.exit(defauts_frames.main(sys.argv[1:]))
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=1080); ap.add_argument("--height", type=int, default=1920)
    ap.add_argument("--voix"); ap.add_argument("--plans", default=PLANS_DEFAUT)
    ap.add_argument("--dense", default="226-285", help="plage densifiee (une image sur 2)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    plans = parse_plans(a.plans)
    inf = infos(a.video)
    fps = inf["fps"] or 30
    pas = max(1, round(fps * 0.5))
    d0, d1 = (int(x) for x in a.dense.split("-"))
    bornes = sorted({p[1] for p in plans[1:]})
    trans = {f for b in bornes for f in range(b - 2, b + 3)}

    par_image, garde = [], {}
    prec, prec_s = None, None
    premiere = None
    for i, rgb in enumerate(lire_images(a.video)):
        f = i + 1
        m, lum = mesures_image(rgb)
        petit = lum[::4, ::4]
        if premiere is None:
            premiere = rgb.copy()
        if prec is not None:
            diff = np.abs(petit - prec)
            m["diff_prec"] = float(diff.mean())
            sombre = (petit < 60) & (prec < 60)
            m["bruit_sombre"] = float(diff[sombre].mean()) if sombre.sum() > 100 else 0.0
        else:
            m["diff_prec"], m["bruit_sombre"] = 0.0, 0.0
        prec = petit
        m["frame"], m["plan"] = f, plan_de(f, plans)
        par_image.append(m)
        if f == 1 or (f - 1) % pas == 0 or (d0 <= f <= d1 and f % 2 == 0) or f in trans:
            garde[f] = rgb.copy()
        derniere = rgb
    garde[par_image[-1]["frame"]] = derniere

    # alertes
    alertes = []
    med = {}
    for nom, _, _ in plans:
        v = [m["diff_prec"] for m in par_image if m["plan"] == nom and m["frame"] > 1]
        med[nom] = float(np.median(v)) if v else 0
    for m in par_image:
        f, p = m["frame"], m["plan"]
        for cle, pt in (("halo_orange", 1), ("rose", 2), ("hors_palette", 10), ("sature", 2), ("bords_contours", 8)):
            if m[cle] > SEUILS[cle]:
                alertes.append({"point": pt, "type": cle, "frame": f, "plan": p, "valeur": round(m[cle], 4)})
        if m["p2_lum"] > SEUILS["noir_releve"]:
            alertes.append({"point": 3, "type": "voile_laiteux", "frame": f, "plan": p, "valeur": round(m["p2_lum"], 1)})
        if m["bruit_sombre"] > SEUILS["bruit_sombre"]:
            alertes.append({"point": 4, "type": "scintillement_sombre", "frame": f, "plan": p, "valeur": round(m["bruit_sombre"], 2)})
        if f > 1 and f not in trans and med[p] > 0 and m["diff_prec"] > SEUILS["pic_diff"] * max(med[p], 1.0):
            alertes.append({"point": 6 if p == "m1" else 9, "type": "saut_brusque", "frame": f, "plan": p,
                            "valeur": round(m["diff_prec"], 2), "mediane_plan": round(med[p], 2)})
    # regrouper par type et plan
    resume = {}
    for al in alertes:
        k = f"{al['type']}|{al['plan']}"
        r = resume.setdefault(k, {"point": al["point"], "type": al["type"], "plan": al["plan"], "nb": 0, "frames": [], "max": 0})
        r["nb"] += 1; r["frames"].append(al["frame"]); r["max"] = max(r["max"], al["valeur"])
    for r in resume.values():
        fr = r["frames"]; r["frames"] = fr if len(fr) <= 8 else fr[:4] + ["..."] + fr[-3:]

    lp = np.dot(premiere[::4, ::4].astype(np.float32), [0.299, 0.587, 0.114])
    ld = np.dot(derniere[::4, ::4].astype(np.float32), [0.299, 0.587, 0.114])
    boucle = float(np.abs(lp - ld).mean())

    frames_alerte = {al["frame"] for al in alertes}
    vg = [(f, plan_de(f, plans), garde[f], f in frames_alerte) for f in sorted(garde)
          if f == 1 or (f - 1) % pas == 0 or f == par_image[-1]["frame"]]
    planche(vg, f"{os.path.basename(a.video)} - toutes les 0,5 s (cadre bleu = zone sure)", os.path.join(a.out, "planche_generale.jpg"))
    vd = [(f, plan_de(f, plans), garde[f], f in frames_alerte) for f in sorted(garde) if d0 <= f <= d1 and f % 2 == 0]
    if vd:
        planche(vd, f"Impression {d0}-{d1}, une image sur 2", os.path.join(a.out, "planche_impression.jpg"))
    vt = [(f, plan_de(f, plans), garde[f], f in frames_alerte) for f in sorted(trans) if f in garde]
    planche(vt, "Transitions (borne -2 .. +2)", os.path.join(a.out, "planche_transitions.jpg"), cols=5)

    # pleines resolutions : frame 1, milieu de chaque plan, derniere, + 8 frames les plus suspectes
    cles = {1, par_image[-1]["frame"]} | {(a_ + b_) // 2 for _, a_, b_ in plans}
    pire = sorted(alertes, key=lambda x: -x["valeur"] if isinstance(x["valeur"], float) else 0)
    for al in pire:
        if len(cles) >= 20:
            break
        cles.add(al["frame"])
    cles = sorted(c for c in cles if c <= par_image[-1]["frame"])
    sel = "+".join(f"eq(n\\,{c - 1})" for c in cles)
    run([FFMPEG, "-v", "error", "-y", "-i", a.video, "-vf", f"select='{sel}'", "-vsync", "0", "-q:v", "3",
         os.path.join(a.out, "plein_%02d.jpg")])
    noms = {f"plein_{i + 1:02d}.jpg": c for i, c in enumerate(cles)}
    for nom, c in noms.items():
        src = os.path.join(a.out, nom)
        if os.path.exists(src):
            os.replace(src, os.path.join(a.out, f"plein_f{c:03d}.jpg"))

    snd = audio(a.video, a.voix) if inf["audio"] else {"absent": True}
    if a.voix and inf["duree_s"] and "voix_parole_s" in snd:
        snd["voix_part"] = round(snd["voix_parole_s"] / inf["duree_s"], 2)
        snd["voix_ok"] = snd["voix_part"] <= 0.60
    rapport = {
        "video": a.video, "infos": inf,
        "format_ok": inf["largeur"] == a.width and inf["hauteur"] == a.height,
        "nb_frames": len(par_image), "seuils": SEUILS,
        "boucle": {"ecart_premiere_derniere": round(boucle, 2), "ok": boucle <= SEUILS["boucle_diff"]},
        "alertes_resume": sorted(resume.values(), key=lambda r: (r["point"], r["plan"])),
        "par_plan": {nom: {k: round(float(np.max([m[k] for m in par_image if m["plan"] == nom] or [0])), 4)
                           for k in ("halo_orange", "orange_vif", "rose", "hors_palette", "sature", "p2_lum",
                                     "bruit_sombre", "diff_prec", "bords_contours")} for nom, _, _ in plans},
        "coupes_par_plan": {nom: [m["frame"] for m in par_image if m["plan"] == nom and m["frame"] > 1
                                  and m["frame"] not in trans and m["diff_prec"] > SEUILS["coupe"]] for nom, _, _ in plans},
        "son": snd, "images_pleines": [f"plein_f{c:03d}.jpg" for c in cles],
        "a_verifier_a_l_oeil": ["5 gravures entieres (plein_*)", "texte double / fantome", "z-fighting",
                                "logo/badge/compteur presents", "hook lisible frame 1", "sous-titres non tronques"],
    }
    with open(os.path.join(a.out, "rapport.json"), "w", encoding="utf-8") as fh:
        json.dump(rapport, fh, ensure_ascii=False, indent=1)
    print(json.dumps({k: rapport[k] for k in ("infos", "boucle", "son")}, ensure_ascii=False))
    for nom, fr in rapport["coupes_par_plan"].items():
        if fr:
            print(f"[pt 6/9] coupes/sauts camera {nom:11s} n={len(fr):3d} frames={fr[:12]}")
    for r in rapport["alertes_resume"]:
        print(f"[pt {r['point']}] {r['type']:22s} {r['plan']:11s} n={r['nb']:3d} max={r['max']} frames={r['frames']}")


if __name__ == "__main__":
    main()
