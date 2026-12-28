# Aide commune aux hooks : le SUIVI en cours = le plus recemment modifie parmi
# SUIVI.md et docs/SUIVI*.md du dossier ; None s'il n'y en a pas.
import glob
import os


def suivi_courant(cwd):
    racine = glob.escape(cwd)
    chemins = glob.glob(os.path.join(racine, "SUIVI.md")) + glob.glob(os.path.join(racine, "docs", "SUIVI*.md"))
    dates = []
    for c in chemins:
        try:
            if os.path.isfile(c):
                dates.append((os.path.getmtime(c), c))
        except OSError:
            pass
    return max(dates)[1] if dates else None
