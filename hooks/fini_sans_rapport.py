#!/usr/bin/env python3
"""Hook Stop : bloque chaque reponse « fini » d'un chantier d'interface sans preuve de comparaison.

Preuves : rapport*.txt / ecart*.png de moins de 6 h (recherche profondeur 3, et dans _verif/
profondeur 4) ; un rapport contenant une ligne ECART non resolue (hors « ECART : aucun ») ne compte
pas ; DERNIERE_VERSION.md citant une version validee. verif_composants.py n'est plus appele
(facultatif, decision l'utilisateur 10/12). Dossiers de code : hooks/chantiers_ui.txt (ou variable
CHANTIERS_UI_TXT), lignes « dossier_code | chemin/DERNIERE_VERSION.md ».
Echappatoire : dire « vérification non faite ». Anti-boucle : stop_hook_active.
Rappels NON bloquants (systemMessage, 11/12) : page citee finie sans _verif/<page>/rapport*.txt recent ;
prod/export/livraison cite fini sans _verif/prod/ recent.
"""
import json
import os
import re
import sys
import time
import traceback
import unicodedata

MOTS = re.compile(r"(?<!\w)(fini|finie|terminee?|c'est fait|livree?|conforme)(?!\w)")
ECHAPPATOIRES = ("verification non faite", "verification pas faite",
                 "pas compare", "comparaison non faite")
REASON = ("Chantier d'interface : pas de rapport de comparaison à la maquette "
          "(verif_pixel / verif-ecran) de moins de 6 h. Lance la comparaison, "
          "cite DERNIERE_VERSION.md, liste les écarts (même vides).")
FIN = " Sinon dis explicitement « vérification non faite » et pourquoi."
IGNORE = {"node_modules", ".git"}
EXT_VISUEL = (".html", ".css", ".qss", ".ui", ".png", ".svg", ".js", ".jsx", ".ts", ".tsx",
              ".jpg", ".jpeg", ".blend", ".pptx", ".pdf", ".mp4")
RE_UI_PY = re.compile(r"^[ \t]*(?:from[ \t]+|import[ \t]+(?:[\w.]+(?:[ \t]+as[ \t]+\w+)?[ \t]*,[ \t]*)*)"
                      r"(?:PySide\d?|PyQt\d?|[Tt]kinter)\b", re.M)
HOOKS = os.path.join(os.path.expanduser("~"), ".claude", "hooks")
REASON_ECART = ("Chantier d'interface : rapport avec écart(s) non résolu(s) "
                "(ligne ECART dans le rapport). Corrige les écarts ou relance la comparaison.")
RE_ECART = re.compile(r"^[\s\-\*]*ecarts?(?!\w)(?!\s*:?\s*aucun)")


def norm(s):
    s = unicodedata.normalize("NFD", s.replace("’", "'"))
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def _np(p):
    return os.path.normcase(os.path.abspath(p.replace("/", os.sep))).rstrip(os.sep)


def chantier_code(cwd):
    """cwd dans un dossier_code de chantiers_ui.txt -> (racines, dv) ou None."""
    f = os.environ.get("CHANTIERS_UI_TXT") or os.path.join(HOOKS, "chantiers_ui.txt")
    try:
        with open(f, encoding="utf-8", errors="replace") as fh:
            lignes = fh.read().splitlines()
    except OSError:
        return None
    c = _np(cwd)
    for l in lignes:
        l = l.strip()
        if not l or l.startswith("#") or "|" not in l:
            continue
        code, dv = (x.strip() for x in l.split("|", 1))
        if not code or not dv:
            continue
        k = _np(code)
        if c == k or c.startswith(k + os.sep):
            dv = os.path.abspath(dv.replace("/", os.sep))
            return list(dict.fromkeys([os.path.abspath(code.replace("/", os.sep)),
                                       os.path.dirname(dv)])), dv
    return None


def _py_interface(path):
    """Le .py importe-t-il PySide / PyQt / tkinter ? (64 Ko lus au plus ; illisible : oui)."""
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return bool(RE_UI_PY.search(f.read(65536)))
    except OSError:
        return True


def indice_visuel(d, dv):
    """Un DERNIERE_VERSION.md seul (sans dossier maquette a cote) : y a-t-il du visuel ?"""
    try:
        with open(dv, encoding="utf-8", errors="replace") as f:
            txt = norm(f.read())
    except OSError:
        return True
    if any(m in txt for m in ("maquette", "ecran", "rendu", "visuel", "couleur")):
        return True
    for root, dirs, files in os.walk(d):
        dirs[:] = [x for x in dirs if x not in IGNORE]
        if any(x.lower().startswith("maquette") for x in dirs) or \
                any(n.lower().endswith(EXT_VISUEL) for n in files) or \
                any(n.lower().endswith(".py") and _py_interface(os.path.join(root, n)) for n in files):
            return True
        if root.count(os.sep) - d.count(os.sep) >= 3:
            dirs[:] = []
    return False


def detecte(cwd):
    """Retourne (racines, derniere_version) ou None si pas un chantier d'interface."""
    cc = chantier_code(cwd)
    if cc:
        return cc
    d = os.path.abspath(cwd)
    for _ in range(4):
        racines, dv = [], None
        try:
            for n in os.listdir(d):
                p = os.path.join(d, n)
                if n == "DERNIERE_VERSION.md" and os.path.isfile(p):
                    dv = p
                elif n.lower().startswith("maquette"):
                    racines.append(p if os.path.isdir(p) else d)
        except OSError:
            pass
        if dv or racines:
            if not racines and not indice_visuel(d, dv):
                return None
            if dv:
                racines.insert(0, d)
            return list(dict.fromkeys(racines)) or [d], dv
        p = os.path.dirname(d)
        if p == d:
            break
        d = p
    return None


def derniere_reponse(data):
    m = data.get("last_assistant_message")
    if isinstance(m, str) and m.strip():
        return m
    path = data.get("transcript_path")
    if not path or not os.path.isfile(path):
        return ""
    last = ""
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                o = json.loads(line)
            except Exception:
                continue
            if not isinstance(o, dict):
                continue
            msg = o.get("message") if isinstance(o.get("message"), dict) else o
            if o.get("type") != "assistant" and msg.get("role") != "assistant":
                continue
            c = msg.get("content")
            if isinstance(c, str):
                t = c
            elif isinstance(c, list):
                t = "\n".join(b.get("text", "") for b in c
                              if isinstance(b, dict) and b.get("type") == "text")
            else:
                t = ""
            if t.strip():
                last = t
    return last


def _recent(path, limite):
    try:
        return os.path.getmtime(path) >= limite
    except OSError:
        return False


def _est_rapport(n):
    l = n.lower()
    return (l.startswith("rapport") and l.endswith(".txt")) or \
           (l.startswith("ecart") and l.endswith(".png"))


def _a_ecart(path):
    if not path.lower().endswith(".txt"):
        return False
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return any(RE_ECART.match(norm(l)) for l in f)
    except OSError:
        return False


def _parcours(base, prof_max, limite, etat):
    """etat: dict ok/ecart mis a jour (rapport valide / rapport avec ecart)."""
    base = os.path.abspath(base)
    prof0 = base.count(os.sep)
    for root, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in IGNORE]
        if root.count(os.sep) - prof0 >= prof_max:
            dirs[:] = []
        for n in files:
            p = os.path.join(root, n)
            if _est_rapport(n) and _recent(p, limite):
                if _a_ecart(p):
                    etat["ecart"] = True
                else:
                    etat["ok"] = True
                    return


def rapport_recent(cwd, racines, heures=6, extra=()):
    """Retourne 'ok', 'ecart' (rapports recents mais tous avec ecart) ou None."""
    limite = time.time() - heures * 3600
    etat = {}
    _parcours(cwd, 3, limite, etat)
    for r in extra:
        if not etat.get("ok") and os.path.isdir(r):
            _parcours(r, 3, limite, etat)
    for r in racines:
        v = os.path.join(r, "_verif")
        if not etat.get("ok") and os.path.isdir(v):
            _parcours(v, 4, limite, etat)
    return "ok" if etat.get("ok") else ("ecart" if etat.get("ecart") else None)


def controle_version(dv, racine):
    """Retourne la liste des raisons supplementaires liees a DERNIERE_VERSION.md."""
    raisons = []
    try:
        with open(dv, encoding="utf-8", errors="replace") as f:
            txt = f.read()
    except OSError:
        return raisons
    if not any("valid" in norm(l) for l in txt.splitlines()):
        raisons.append("DERNIERE_VERSION.md ne cite aucune version validée par l'utilisateur.")
    return raisons


PAGE_RE = re.compile(r"(?:\bpages?|\becrans?)\s+[«\"'`]?([a-z0-9][a-z0-9_-]{2,})|\b([a-z0-9][a-z0-9_-]{1,})\.html\b")
PAGE_IGNORE = {"web", "des", "les", "une", "est", "pas", "que", "qui", "sur", "avec", "dans",
               "pour", "toutes", "tous", "toute", "tout", "suivante", "precedente", "unique",
               "principale", "blanche", "complete", "finale", "ecran", "page", "pages",
               "html", "css"}
PROD_RE = re.compile(r"(?<!\w)(mise en prod|en production|en prod|version de prod\w*|build de prod\w*|"
                     r"export\w*|livraison|livre\w*)(?!\w)")


def _verif_dirs(cwd, racines, dv):
    bases = [cwd] + list(racines) + ([os.path.dirname(dv)] if dv else [])
    out = []
    for b in bases:
        v = os.path.join(b, "_verif")
        if os.path.isdir(v) and v not in out:
            out.append(v)
    return out


def _fichier_recent(dossier, limite, prefixe_rapport):
    for root, dirs, files in os.walk(dossier):
        if root.count(os.sep) - dossier.count(os.sep) >= 3:
            dirs[:] = []
        for n in files:
            if prefixe_rapport and not _est_rapport(n):
                continue
            if _recent(os.path.join(root, n), limite):
                return True
    return False


def rappels_doux(reponse, cwd, racines, dv):
    """Liste de rappels non bloquants (page finie sans rapport, prod sans _verif/prod)."""
    limite = time.time() - 6 * 3600
    verifs = _verif_dirs(cwd, racines, dv)
    msgs = []
    pages = []
    for phrase in re.split(r"[.!?\n]+", norm(reponse)):
        if not MOTS.search(phrase):
            continue
        for m in PAGE_RE.finditer(phrase):
            nom = (m.group(1) or m.group(2) or "").strip("-_")
            if nom and nom not in PAGE_IGNORE and nom not in pages:
                pages.append(nom)
    manquantes = []
    for nom in pages[:6]:
        ok = False
        for v in verifs:
            try:
                noms = {d.lower(): d for d in os.listdir(v)}
            except OSError:
                continue
            if nom in noms and _fichier_recent(os.path.join(v, noms[nom]), limite, True):
                ok = True
                break
        if not ok:
            manquantes.append(nom)
    if manquantes:
        msgs.append("Rappel (hook, non bloquant) : page(s) citee(s) finie(s) sans _verif/<page>/rapport*.txt "
                    "recent : %s. Lance verif_pixel (--out <projet>/_verif/<page>) ou dis « verification non faite »."
                    % ", ".join(manquantes))
    if PROD_RE.search(norm(reponse)):
        if not any(os.path.isdir(os.path.join(v, "prod")) and
                   _fichier_recent(os.path.join(v, "prod"), limite, False) for v in verifs):
            msgs.append("Rappel (hook, non bloquant) : prod/export/livraison cite fini sans _verif/prod/ recent "
                        "(version servie en http testee avec ses interactions). Fais ce test ou dis-le.")
    return msgs


def log():
    try:
        with open(os.path.join(HOOKS, "_fini_erreurs.log"), "a", encoding="utf-8",
                  newline="\n") as f:
            exc = traceback.format_exc().strip().splitlines()
            f.write("%s %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"),
                                 " / ".join(x.strip() for x in exc[-3:])))
    except Exception:
        pass


def main():
    data = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    if data.get("stop_hook_active"):
        return
    cwd = data.get("cwd") or os.getcwd()
    det = detecte(cwd)
    if not det:
        return
    racines, dv = det
    reponse = derniere_reponse(data)
    if not MOTS.search(norm(reponse)):
        return
    if any(e in norm(reponse) for e in ECHAPPATOIRES):
        return
    raisons = []
    rr = rapport_recent(cwd, racines, extra=racines if chantier_code(cwd) else ())
    if rr == "ecart":
        raisons.append(REASON_ECART)
    elif rr is None:
        raisons.append(REASON)
    if dv:
        raisons += controle_version(dv, os.path.dirname(dv))
    if raisons:
        sys.stdout.write(json.dumps({"decision": "block",
                                     "reason": " ".join(raisons) + FIN}))
        return
    try:
        doux = rappels_doux(reponse, cwd, racines, dv)
    except Exception:
        doux = []
    if doux:
        sys.stdout.write(json.dumps({"systemMessage": " ".join(doux)}))


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        log()
    sys.exit(0)
