#!/usr/bin/env python3
"""git_propre.py <dossier> [fichier ...] : CONSTATE l'état git, ne modifie jamais rien.

Sans fichier = mode strict (tout le dépôt doit être propre).
Avec fichiers = mode « mes fichiers » (seuls ces fichiers comptent ; l'avance de la branche
courante est une info « en attente d'OK de l'utilisateur » ; le reste est listé « pas à moi »).
Codes : 0 = propre ; 1 = sale ; 2 = erreur (échec fermé : toute commande git en échec = 2).
"""
import os
import re
import subprocess
import sys

DELAI = 15
MAXI = 10


class Erreur(Exception):
    pass


def git(cwd, *args):
    """Lance git en lecture seule. Tout échec (absent, délai, code != 0) lève Erreur : jamais None."""
    cmd = ["git", "-c", "core.quotepath=false", "--literal-pathspecs", *args]
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", LC_ALL="C")
    try:
        r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=DELAI,
                           stdin=subprocess.DEVNULL,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except FileNotFoundError:
        raise Erreur("git introuvable")
    except subprocess.TimeoutExpired:
        raise Erreur("délai de %d s dépassé : git %s" % (DELAI, " ".join(args[:2])))
    except OSError as e:
        raise Erreur("git %s : %s" % (" ".join(args[:2]), e))
    if r.returncode != 0:
        msg = (r.stderr or r.stdout or "").strip().splitlines()
        raise Erreur("git %s a échoué (code %d) : %s" % (
            " ".join(args[:2]), r.returncode, msg[0] if msg else "sans message"))
    return r.stdout.rstrip("\n")


def lignes(txt):
    return [x for x in txt.splitlines() if x.strip()]


def chemin_porcelain(ligne):
    p = ligne[3:].split(" -> ")[-1].strip()
    return p[1:-1] if len(p) > 1 and p[0] == '"' and p[-1] == '"' else p


def liste(elts):
    s = ", ".join(elts[:MAXI])
    return s + (", ... (+%d)" % (len(elts) - MAXI) if len(elts) > MAXI else "")


def worktrees(txt):
    """Analyse `git worktree list --porcelain` : le premier bloc est le worktree principal."""
    res, cur = [], None
    for l in txt.splitlines() + [""]:
        if not l.strip():
            if cur:
                res.append(cur)
            cur = None
            continue
        cle, _, val = l.partition(" ")
        if cle == "worktree":
            cur = {"chemin": val, "branche": "(HEAD détachée)", "etat": []}
        elif cur is not None:
            if cle == "branch":
                cur["branche"] = val.replace("refs/heads/", "", 1)
            elif cle in ("locked", "prunable", "bare"):
                cur["etat"].append(cle)
    return res


def constat(dossier, fichiers):
    """Renvoie (code, lignes à afficher). code : 0 propre, 1 sale."""
    if not os.path.isdir(dossier):
        raise Erreur("dossier introuvable : " + dossier)
    if git(dossier, "rev-parse", "--is-inside-work-tree") != "true":
        raise Erreur("pas dans un dossier de travail git : " + dossier)
    racine = git(dossier, "rev-parse", "--show-toplevel")

    bases = lignes(git(racine, "for-each-ref", "--format=%(refname:short)",
                       "refs/heads/master", "refs/heads/main"))
    base = "master" if "master" in bases else ("main" if "main" in bases else None)
    if base is None:
        raise Erreur("ni master ni main dans ce dépôt")

    branche = git(racine, "branch", "--show-current")
    hors = 0
    if branche != base:
        hors = int(git(racine, "rev-list", "--count", base + "..HEAD"))
    nom_branche = branche or "(HEAD détachée)"

    tout = lignes(git(racine, "status", "--porcelain"))
    non_fus = lignes(git(racine, "branch", "--no-merged", base, "--format=%(refname:short)"))
    wts = worktrees(git(racine, "worktree", "list", "--porcelain"))
    en_plus = wts[1:]
    amont = git(racine, "for-each-ref", "--format=%(upstream:short) %(upstream:track)",
                "refs/heads/" + base).strip()

    raisons, infos = [], []
    strict = not fichiers
    if strict:
        if tout:
            raisons.append("%d fichier(s) non commités" % len(tout))
            infos.append("Non commités (%d) : %s" % (len(tout), liste([x.strip() for x in tout])))
    else:
        rels = []
        for f in fichiers:
            absolu = f if os.path.isabs(f) else os.path.join(dossier, f)
            rel = os.path.relpath(os.path.realpath(absolu), os.path.realpath(racine))
            rel = rel.replace("\\", "/")
            if rel == ".." or rel.startswith("../") or os.path.isabs(rel):
                raise Erreur("fichier hors du dépôt : " + f)
            if not os.path.lexists(absolu) and not git(racine, "ls-files", "--", rel):
                raise Erreur("fichier introuvable et non suivi par git (faute de frappe ?) : " + f)
            rels.append(rel)
        miens = lignes(git(racine, "status", "--porcelain", "--", *rels))
        if miens:
            raisons.append("%d de mes fichiers non commités" % len(miens))
            infos.append("À moi, non commités (%d) : %s" % (
                len(miens), liste([x.strip() for x in miens])))
        vus = set(miens)
        ch_miens = [chemin_porcelain(x) for x in miens]
        autres = [x for x in tout if x not in vus and not (
            chemin_porcelain(x).endswith("/")
            and any(c.startswith(chemin_porcelain(x)) for c in ch_miens))]
        if autres:
            infos.append("Pas à moi, non commités (%d) : %s" % (
                len(autres), liste([x.strip() for x in autres])))

    if branche != base and hors:
        if strict:
            raisons.append("branche courante %s : %d commit(s) hors %s" % (nom_branche, hors, base))
        else:
            infos.append("branche %s : %d commit(s) en attente d'OK de l'utilisateur" % (nom_branche, hors))

    autres_br = [b for b in non_fus if b != branche]
    if strict:
        if autres_br:
            raisons.append("%d autre(s) branche(s) non fusionnée(s) dans %s" % (len(autres_br), base))
            infos.append("Branches non fusionnées (%d) : %s" % (len(autres_br), liste(autres_br)))
        if en_plus:
            raisons.append("%d worktree(s) en plus du principal" % len(en_plus))
    elif autres_br:
        infos.append("Pas à moi, branches non fusionnées dans %s (%d) : %s" % (
            base, len(autres_br), liste(autres_br)))

    if en_plus:
        ici = os.path.normcase(os.path.realpath(racine))
        desc = ["%s [%s%s%s]" % (
            w["chemin"], w["branche"], "".join(", " + e for e in w["etat"]),
            ", ICI = worktree de cette session" if os.path.normcase(
                os.path.realpath(w["chemin"])) == ici else "") for w in en_plus]
        infos.append("%sorktrees en plus (%d) : %s" % (
            "W" if strict else "Pas à moi, w", len(en_plus), liste(desc)))
    else:
        infos.append("Worktrees : le principal seulement")

    if not amont:
        ligne = "%s jamais en ligne (pas d'upstream)" % base
    else:
        nom = amont.split()[0]
        m = re.search(r"ahead (\d+)", amont)
        if "[gone]" in amont:
            ligne = "upstream %s disparu" % nom
        elif m:
            ligne = "%s commit(s) validés pas en ligne (%s)" % (m.group(1), nom)
        else:
            ligne = "à jour avec %s (d'après le dernier fetch)" % nom
    infos.append("En ligne : " + ligne)

    tete = "GIT PROPRE : ROUGE (%s)" % " ; ".join(raisons) if raisons else "GIT PROPRE : VERT"
    entete = [tete,
              "Dépôt : %s ; mode : %s" % (racine, "strict" if strict else
                                          "mes fichiers (%d)" % len(fichiers)),
              "Branche courante : %s (base : %s)" % (nom_branche, base)]
    return (1 if raisons else 0), entete + infos


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    try:
        if len(argv) < 2 or argv[1] in ("-h", "--help"):
            raise Erreur("usage : git_propre.py <dossier> [fichier ...]")
        code, sortie = constat(argv[1], argv[2:])
    except Erreur as e:
        print("GIT PROPRE : ERREUR (%s)" % e)
        return 2
    except Exception as e:  # échec fermé : jamais de trace Python avec un code 1
        print("GIT PROPRE : ERREUR (%s : %s)" % (type(e).__name__, e))
        return 2
    print("\n".join(sortie))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
