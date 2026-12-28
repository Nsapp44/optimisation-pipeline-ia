#!/usr/bin/env python3
"""Verifie que les composants valides (section « Composants validés » de DERNIERE_VERSION.md)
sont presents dans le code source.

Usage : python verif_composants.py <DERNIERE_VERSION.md> <dossier_source> [<dossier_source> ...]
Codes : 0 tout OK ; 1 au moins un ABSENT / FICHIER MANQUANT ; 2 section ou tableau introuvable.
"""
import os
import re
import sys
import unicodedata

EXT = {".py", ".html", ".css", ".js", ".astro", ".ts", ".tsx", ".jsx", ".vue", ".json"}
IGNORE = {"node_modules", ".git", "_archive", "_sauvegardes", "_propositions", "__pycache__"}
MAX_LIGNES = 18


def norm(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def lire_section(lignes):
    """Retourne les lignes de la section « Composants validés » (ou None)."""
    debut = None
    niveau = 0
    for i, l in enumerate(lignes):
        m = re.match(r"^\s{0,3}(#{1,6})\s+(.*)$", l)
        if m and "composants valid" in norm(m.group(2)):
            debut, niveau = i + 1, len(m.group(1))
            break
    if debut is None:
        return None
    out = []
    for l in lignes[debut:]:
        m = re.match(r"^\s{0,3}(#{1,6})\s", l)
        if m and len(m.group(1)) <= niveau:
            break
        out.append(l)
    return out


def cellules(ligne):
    t = ligne.strip()
    if t.startswith("|"):
        t = t[1:]
    if t.endswith("|"):
        t = t[:-1]
    return [c.strip() for c in t.split("|")]


def lire_tableau(section):
    rows = [cellules(l) for l in section if l.strip().startswith("|")]
    rows = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?|", c) for c in r)]
    if len(rows) < 2:
        return None
    ent = [norm(c) for c in rows[0]]

    def col(mot):
        for i, c in enumerate(ent):
            if mot in c:
                return i
        return None

    ic, iff, im = col("composant"), col("fichier"), col("marqueur")
    if im is None:
        return None
    res = []
    for r in rows[1:]:
        if im >= len(r):
            continue
        cel = r[im]
        marq = re.findall(r"`([^`]+)`", cel)
        if not marq:
            marq = [p.strip() for p in cel.split(";") if p.strip()]
        if not marq:
            continue
        nom = r[ic] if ic is not None and ic < len(r) else "?"
        fic = r[iff].strip("` ") if iff is not None and iff < len(r) else ""
        res.append((nom, fic, marq))
    return res or None


def charger_sources(dossiers):
    fichiers = []
    for d in dossiers:
        for root, dirs, files in os.walk(d):
            dirs[:] = [x for x in dirs if x not in IGNORE]
            for n in files:
                if os.path.splitext(n)[1].lower() in EXT:
                    p = os.path.join(root, n)
                    try:
                        with open(p, encoding="utf-8", errors="replace") as f:
                            fichiers.append((p, f.read()))
                    except OSError:
                        pass
    return fichiers


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(argv) < 3:
        print("Usage : verif_composants.py <DERNIERE_VERSION.md> <dossier_source> [...]")
        return 2
    md = argv[1]
    try:
        with open(md, encoding="utf-8", errors="replace") as f:
            lignes = f.read().splitlines()
    except OSError as e:
        print("Lecture impossible : %s" % e)
        return 2
    section = lire_section(lignes)
    tab = lire_tableau(section) if section is not None else None
    if tab is None:
        print("Section « Composants validés » introuvable ou tableau vide : "
              "ajoute une section Composants validés (| composant | fichier validé | marqueur | pages |).")
        return 2
    base = os.path.dirname(os.path.abspath(md))
    sources = charger_sources(argv[2:])
    sortie = []
    bad = 0
    for nom, fic, marqueurs in tab:
        manque = bool(fic) and not os.path.exists(os.path.join(base, fic))
        details = []
        for m in marqueurs:
            n, premier = 0, ""
            for p, txt in sources:
                c = txt.count(m)
                if c:
                    n += c
                    premier = premier or p
            details.append((m, n, premier))
        absents = [d for d in details if d[1] == 0]
        if manque:
            statut, bad = "FICHIER MANQUANT", bad + 1
        elif absents:
            statut, bad = "ABSENT", bad + 1
        else:
            statut = "OK"
        if absents:
            m, n, premier = absents[0]
        else:
            m, n, premier = min(details, key=lambda d: d[1])
        marq_aff = " ; ".join(d[0] for d in details) if statut == "OK" else m
        suffixe = "%d occurrences / %s" % (n, os.path.basename(premier) if premier else "-")
        if manque:
            suffixe = "fichier validé introuvable : %s" % fic
        sortie.append("%s  %s  %s  (%s)" % (statut, nom, marq_aff, suffixe))
    if len(sortie) > MAX_LIGNES:
        # garde d'abord les non-OK
        non_ok = [l for l in sortie if not l.startswith("OK")]
        ok = [l for l in sortie if l.startswith("OK")]
        garde = (non_ok + ok)[:MAX_LIGNES]
        sortie = garde + ["... (+%d lignes)" % (len(tab) - MAX_LIGNES)]
    sortie.append("Total : %d composants, %d en défaut" % (len(tab), bad))
    print("\n".join(sortie))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
