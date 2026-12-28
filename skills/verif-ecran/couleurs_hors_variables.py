#!/usr/bin/env python3
"""Couleurs ecrites en dur au lieu d'une variable CSS (--nom).

Usage : python couleurs_hors_variables.py <fichier ou dossier> [...] [--tolere "#fff,#000"] [--js]
Lit CSS, blocs <style>, attributs style= et de dessin (fill, stroke...). --js : aussi les chaines JavaScript
(ecarte par defaut : ce sont surtout des matieres 3D et des dessins canvas, qui ne lisent pas les variables).
Une couleur est permise seulement dans la definition d'une variable (--x: ...).
Codes : 0 rien ; 1 au moins une couleur en dur ; 2 aucun fichier lisible ou aucune variable de couleur trouvee.
Ne voit pas : couleurs nommees (red), QSS Python, couleurs calculees.
"""
import collections
import os
import re
import sys

STYLE, JS = {".css", ".html", ".htm", ".astro", ".vue", ".svelte"}, {".js", ".mjs", ".ts", ".jsx", ".tsx"}
IGNORE = {"node_modules", ".git", "dist", "_archive", "_sauvegardes", "_propositions", "_verif", "__pycache__"}
HEX = r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![\w-])"
COULEUR = re.compile(r"(?<![\w/&])" + HEX + r"|\b(?:rgba?|hsla?|oklch|oklab|lab|lch)\((?!\s*(?:from\s+)?var\()[^()]*\)")
DECL = re.compile(r"(--[\w-]+|[\w-]+)\s*:\s*([^;{}]*)")
ATTR = re.compile(r"\b(fill|stroke|stop-color|flood-color|bgcolor|color)\s*=\s*([\"'])(.*?)\2", re.I)


def blanchir(motif, t, flags=re.S):
    """Efface sans changer les numeros de ligne."""
    return re.sub(motif, lambda m: re.sub(r"[^\n]", " ", m[0]), t, flags=flags)


def normaliser(c):
    c = re.sub(r"\s+", "", c.lower())
    if c.startswith("#"):
        h = c[1:]
        h = "".join(x * 2 for x in h) if len(h) in (3, 4) else h
        return "#" + (h[:6] if len(h) == 8 and h.endswith("ff") else h)
    m = re.fullmatch(r"rgba?\((\d+),(\d+),(\d+)(?:,(1|1\.0))?\)", c)
    return "#%02x%02x%02x" % tuple(min(255, int(x)) for x in m.groups()[:3]) if m else c


def morceaux(chemin, t, js):
    """(position, propriete, valeur) pour chaque endroit ou une couleur peut etre ecrite."""
    ext = os.path.splitext(chemin)[1].lower()
    t = blanchir(r"/\*.*?\*/|<!--.*?-->", t)
    t = blanchir(r"url\([^)]*\)", t)
    if ext == ".css":
        zones = [(0, t)]
    elif ext in STYLE:
        zones = [(m.start(1), m[1]) for m in re.finditer(r"<style[^>]*>(.*?)</style>", t, re.S | re.I)]
        zones += [(m.start(2), m[2]) for m in re.finditer(r"\sstyle\s*=\s*([\"'])(.*?)\1", t, re.S | re.I)]
        for m in () if not js else re.finditer(r"<script(?![^>]*\bld\+json)[^>]*>(.*?)</script>", t, re.S | re.I):
            yield from chaines(m.start(1), m[1])
        sans = blanchir(r"<style[^>]*>.*?</style>|<script[^>]*>.*?</script>", t, re.S | re.I)
        for m in ATTR.finditer(sans):
            yield m.start(3), m[1], m[3]
    else:
        yield from chaines(0, t)
        return
    for base, z in zones:
        for m in DECL.finditer(z):
            yield base + m.start(2), m[1], m[2]


def chaines(base, t):
    for m in re.finditer(r"\"[^\"\n]*\"|'[^'\n]*'|`[^`]*`", blanchir(r"(?<![:\"'])//[^\n]*", t, 0)):
        yield base + m.start(), "(js)", re.sub(r"(--[\w-]+\s*:)[^;}`\"']*", lambda k: " " * len(k[0]), m[0])


def fichiers(cibles, js):
    for c in cibles:
        if os.path.isfile(c):
            yield c
        for root, dirs, noms in os.walk(c):
            dirs[:] = [d for d in dirs if d not in IGNORE]
            for n in noms:
                if os.path.splitext(n)[1].lower() in (STYLE | JS if js else STYLE) and ".min." not in n:
                    yield os.path.join(root, n)


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    tolere, js = set(), "--js" in argv
    argv = [a for a in argv if a != "--js"]
    if "--tolere" in argv:
        i = argv.index("--tolere")
        tolere = {normaliser(x) for x in argv[i + 1].split(",")}
        del argv[i:i + 2]
    if not argv:
        print(__doc__)
        return 2
    variables, dur, lus = collections.defaultdict(set), collections.defaultdict(list), 0
    for f in fichiers(argv, js):
        try:
            t = open(f, encoding="utf-8-sig", errors="replace").read()
        except OSError as e:
            print("ILLISIBLE %s : %s" % (f, e))
            continue
        lus += 1
        for pos, prop, val in morceaux(f, t, js):
            for m in COULEUR.finditer(val):
                c = normaliser(m[0])
                if prop.startswith("--"):
                    variables[c].add(prop)
                elif c not in tolere:
                    dur[c].append("%s:%d (%s)" % (f.replace("\\", "/"), t.count("\n", 0, pos + m.start()) + 1, prop))
    if not lus:
        print("Aucun fichier lisible.")
        return 2
    n = sum(map(len, dur.values()))
    connues = {c: v for c, v in dur.items() if c in variables}
    print("%d fichiers, %d couleurs en variables, %d couleurs en dur (%d valeurs)" % (lus, len(variables), n, len(dur)))
    for titre, lot in (("DEJA EN VARIABLE, a remplacer", connues), ("HORS PALETTE, a justifier ou retirer", {c: v for c, v in dur.items() if c not in variables})):
        if lot:
            print("\n" + titre)
        for c, v in sorted(lot.items(), key=lambda x: -len(x[1])):
            print("  %-26s x%-3d %s%s" % (c, len(v), "var(%s)  " % ", ".join(sorted(variables[c])) if c in variables else "", " ; ".join(v[:3]) + (" ..." if len(v) > 3 else "")))
    if not variables:
        print("\nAucune variable de couleur : pas de palette a comparer.")
        return 2
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
