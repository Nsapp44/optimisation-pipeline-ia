"""Calage camera sur 6 coins d'un objet vu sur une image de reference (1536x1024), moindres carres.
Monde : facade y=0 (normale -Y), x 0..W, z 0..H (H=1,20 fixe = echelle), corps vers +y (D).
Inconnues : position camera (3), lacet/tangage/roulis (3), focale px, W, D.
Sortie : cam_fit.json (lens mm pour capteur 36 mm, position, rotation_euler XYZ Blender) + points de facade retro-projetes."""
import json, math, sys
import numpy as np
from scipy.optimize import least_squares

IW, IH, H = 1536, 1024, 1.20
PTS = {  # (monde en fonction de W, D) -> pixel mesure sur la grille
    "A_av_haut_g": ((0, 0, H), (283, 18)), "B_av_haut_d": (("W", 0, H), (845, 45)),
    "C_av_bas_g": ((0, 0, 0), (283, 1000)), "D_av_bas_d": (("W", 0, 0), (845, 967)),
    "E_ar_haut_g": ((0, "D", H), (140, 58)), "F_ar_bas_g": ((0, "D", 0), (140, 915)),
}
# repere de facade a retro-projeter (pixels de la photo)
FAC = {"hublot_c": (575, 460), "hublot_haut": (590, 205), "hublot_bas": (590, 713), "hublot_g": (350, 460),
       "hublot_d": (800, 460), "vitre_haut": (585, 275), "vitre_bas": (585, 640),
       "plaque_hg": (470, 65), "plaque_bd": (752, 163), "ecran_hg": (493, 85), "ecran_bd": (622, 145), "bouton_c": (695, 118),
       "ch1_hg": (770, 337), "ch1_bd": (815, 405), "ch2_hg": (770, 500), "ch2_bd": (815, 568),
       "joint_bandeau_g": (285, 172), "joint_plinthe_g": (285, 918), "joint_plinthe_d": (845, 893), "joint_bandeau_d": (845, 185)}


def rot(yaw, pitch, roll):
    # camera regarde +y monde a yaw=0 ; repere camera : x droite, y bas, z avant (convention vision)
    cy, sy, cp, sp, cr, sr = map(lambda f: f, (math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch), math.cos(roll), math.sin(roll)))
    Rz = np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]])          # lacet autour de z monde
    Rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])          # tangage
    Ry = np.array([[cr, 0, sr], [0, 1, 0], [-sr, 0, cr]])          # roulis autour de l'axe de visee
    base = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]])            # monde (x, y avant, z haut) -> vision (x, y bas, z avant) : lignes = axes cam en monde
    Rw = Rz @ Rx @ Ry                                              # orientation camera dans le monde (colonnes : droite, avant, haut)
    right, fwd, up = Rw[:, 0], Rw[:, 1], Rw[:, 2]
    return np.stack([right, -up, fwd])                              # monde -> vision


def proj(p, X):
    cx, cy_, cz, yaw, pitch, roll, f, W, D = p
    R = rot(yaw, pitch, roll); c = np.array([cx, cy_, cz])
    v = R @ (np.asarray(X) - c)
    return np.array([IW / 2 + f * v[0] / v[2], IH / 2 + f * v[1] / v[2]])


def monde(spec, W, D):
    return np.array([W if a == "W" else D if a == "D" else a for a in spec], float)


def resid(p):
    W, D = p[7], p[8]
    return np.concatenate([proj(p, monde(s, W, D)) - np.array(px) for s, px in PTS.values()])


p0 = [-1.5, -5.5, 0.8, -0.4, 0.0, 0.0, 3700, 0.78, 0.7]
r = least_squares(resid, p0, x_scale=[1, 1, 1, 0.1, 0.1, 0.1, 500, 0.1, 0.1])
p = r.x; res = resid(p).reshape(-1, 2)
print("residus px :", {k: tuple(np.round(e, 1)) for k, e in zip(PTS, res)}, "rms %.1f" % np.sqrt((res ** 2).mean()))
cx, cy_, cz, yaw, pitch, roll, f, W, D = p
print("W %.3f D %.3f  f %.0f px -> lens %.1f mm (capteur 36, largeur %d)" % (W, D, f, f * 36 / IW, IW))

# retro-projection sur la facade y=0
R = rot(yaw, pitch, roll); c = np.array([cx, cy_, cz])
fac = {}
for k, (u, v) in FAC.items():
    d = R.T @ np.array([(u - IW / 2) / f, (v - IH / 2) / f, 1.0])
    t = -c[1] / d[1]; P = c + t * d; fac[k] = (round(P[0], 4), round(P[2], 4))
for k, v in fac.items(): print("  %-16s x %.3f z %.3f" % (k, *v))

# rotation Blender : camera regarde -Z local, Y local = haut
Rw = R.T  # colonnes : droite, bas, avant (monde)
right, down, fwd = Rw[:, 0], Rw[:, 1], Rw[:, 2]
M = np.stack([right, -down, -fwd], 1)          # colonnes = X, Y, Z locaux Blender en monde
sy_ = math.sqrt(M[0, 0] ** 2 + M[1, 0] ** 2)
ex = math.atan2(M[2, 1], M[2, 2]); ey = math.atan2(-M[2, 0], sy_); ez = math.atan2(M[1, 0], M[0, 0])
out = dict(W=W, D=D, H=H, lens=f * 36 / IW, sensor=36, pos=[cx, cy_, cz], rot=[ex, ey, ez], rms=float(np.sqrt((res ** 2).mean())),
           residus={k: list(map(float, e)) for k, e in zip(PTS, res)}, facade=fac, res_ref=[IW, IH])
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "cam_fit.json", "w"), indent=1)
print("rot euler", [round(math.degrees(a), 2) for a in out["rot"]], "pos", [round(a, 3) for a in out["pos"]])
