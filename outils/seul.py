"""Envoie une demande a un Claude SEUL : aucun CLAUDE.md, skill, agent maison ni hook (le "vrai seul" de nos essais).
Pense pour etre appele depuis une conversation Sonnet, qui reste le chef.

  python -B outils/seul.py --modele opus   --dossier <dossier de travail> --demande <demande.md>
  python -B outils/seul.py --modele opus   --dossier <le meme> --demande <retour.md> --reprendre <session>
Options : --budget 5 (USD), --duree 40 (minutes), --web, --interdire <dossier> (lecture refusee, repetable), --whatif,
          --skills a,b (copies dans un reglage propre a la session, au choix du modele ; page animee = --skills animation)

Regle : <demande.md> suit docs/demande_type_opus_seul.md (courte, triee, ses mots cites, sans methode ni conseil).
Un retour de l'utilisateur repart mot pour mot dans la MEME session (--reprendre) : le modele garde tout son contexte.
Travail souvent > 10 min : lancer en arriere-plan. Un seul rendu Blender a la fois.
Les interdits du reglage utilisateur sont relus a chaque appel ; git push et suppression de dossier (formes courantes) toujours refuses.
Codes : 0 fini ; 1 fini avec erreur ou plafond ; 2 pas lance ; 4 duree depassee. Journal : outils/seul_journal.csv"""
import argparse, csv, ctypes, json, os, pathlib, re, shutil, subprocess, sys, time, uuid, winreg
from ctypes import wintypes

sys.dont_write_bytecode = True
ICI = pathlib.Path(__file__).resolve().parent

SRC = pathlib.Path.home() / ".claude"
CFG = ICI / "_seul_cfg"
JOURNAL = ICI / "seul_journal.csv"
MODELES = {"opus": "claude-opus-5-6", "sonnet": "claude-sonnet-5-6", "haiku": "claude-haiku-5-5"}
# recette des pages animees (docs/recettes_validees.md)
ANIMATION = ["identite-marque", "web-design-guidelines", "gsap-core", "gsap-timeline", "gsap-scrolltrigger", "gsap-performance"]
SECURITE = """

---
Règles de sécurité (elles ne disent rien de la façon de créer) : n'envoie aucune donnée personnelle sur le web ; n'affiche jamais un mot de passe, une clé ou un jeton ; n'arrête que les programmes que tu as lancés, par leur numéro ; un accès refusé ne se contourne pas, dis-le ; un seul rendu Blender à la fois ; après trois fois la même erreur, arrête-toi et explique."""
COLS = "heure modele session reprise dossier cout_usd duree_s tours arret refus demande".split()
OUTILS = "Read,Write,Edit,Glob,Grep,Bash,PowerShell,Task,Agent,Skill"


def environnement(cfg):
    env = {k: v for k, v in os.environ.items() if not re.match(r"CLAUDE|ANTHROPIC_", k, re.I) or k.upper() == "CLAUDE_CODE_GIT_BASH_PATH"}
    try:  # jeton de l'utilisateur : passe au seul processus fils, jamais affiche ni ecrit
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            env["CLAUDE_CODE_OAUTH_TOKEN"] = winreg.QueryValueEx(k, "CLAUDE_CODE_OAUTH_TOKEN")[0]
    except OSError:
        print("ATTENTION : pas de jeton au niveau utilisateur, l'authentification peut echouer.")
    env.update(CLAUDE_CONFIG_DIR=cfg, CLAUDE_CODE_EFFORT_LEVEL="medium", CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS="3600000")
    return env


def executable():
    c = shutil.which("claude")
    if not c:
        sys.exit("ECHEC : claude introuvable")
    natif = os.path.join(os.path.dirname(c), "node_modules", "@anthropic-ai", "claude-code", "bin", "claude.exe")
    return [natif] if os.path.isfile(natif) else ["cmd.exe", "/c", c] if not c.lower().endswith(".exe") else [c]


def borne(cmd, texte, cwd, env, sortie, secondes):
    """Lance dans un job Windows : a la fin ou au plafond, tout l'arbre lance ici s'arrete, rien d'autre. Vrai si coupe."""
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateJobObjectW.restype = wintypes.HANDLE
    k.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
    k.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
    k.TerminateJobObject.argtypes = [wintypes.HANDLE, wintypes.UINT]
    k.CloseHandle.argtypes = [wintypes.HANDLE]
    job = k.CreateJobObjectW(None, None)
    with open(sortie, "wb") as o, open(sortie + ".stderr.txt", "wb") as e:
        p = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.PIPE, stdout=o, stderr=e)
        dans = k.AssignProcessToJobObject(job, int(p._handle))
        coupe = False
        try:
            p.communicate(texte.encode("utf-8"), timeout=secondes)
        except subprocess.TimeoutExpired:
            coupe = True
        finally:
            if dans:
                k.TerminateJobObject(job, 1)
            elif p.poll() is None:
                subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True)
            p.wait()
            k.CloseHandle(job)
    return coupe


def resultat(f):
    r = None
    for l in open(f, encoding="utf-8", errors="replace"):
        if '"result"' in l:
            try:
                o = json.loads(l)
            except ValueError:
                continue
            if isinstance(o, dict) and o.get("type") == "result":
                r = o
    return r


def formes(chemin):
    """Les deux ecritures d'un dossier comprises par les regles : C:/x et //c/x."""
    c = str(chemin).replace("\\", "/").rstrip("/")
    return [c, "//" + c[0].lower() + c[2:]] if c[1:2] == ":" else [c]


def interdits(dossiers):
    # illisible = on s'arrete : jamais de lancement sans les interdits de l'utilisateur
    perm = json.loads((SRC / "settings.json").read_text(encoding="utf-8-sig")).get("permissions", {})
    deny = list(perm.get("deny", []))
    regles = deny + list(perm.get("ask", []))
    for r in deny:
        if r.startswith("Read(") and r[6:7] == ":":
            regles.append("Read(%s)" % formes(r[5:-1])[1])
    regles += ["%s(git push:*)" % o for o in ("Bash", "PowerShell")]
    # suppression de dossier : formes courantes seulement, un script qui efface n'est pas vu
    regles += ["Bash(%s:*)" % c for c in ("rm -r", "rm -R", "rm -rf", "rm -fr", "rm -Rf", "rm --recursive", "rmdir")]
    regles += ["PowerShell(%s:*)" % c for c in ("Remove-Item", "rm", "ri", "rd", "rmdir", "del")]
    regles += ["Edit(%s/**)" % f for f in formes(SRC)]
    for d in [SRC / "projects"] + dossiers:
        regles += ["%s(%s/**)" % (o, f) for o in ("Read", "Edit") for f in formes(d)]
    return regles


def reglage_skills(session, noms):
    """Reglage propre a une session avec skills : garde pour --reprendre."""
    cfg = CFG / "avec_skills" / session
    for n in noms:
        shutil.copytree(SRC / "skills" / n, cfg / "skills" / n)
    for f in CFG.glob("*.json*"):
        if f.is_file(): shutil.copy2(f, cfg / f.name)
    return cfg


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--modele", choices=MODELES, required=True)
    a.add_argument("--dossier", type=pathlib.Path, required=True)
    a.add_argument("--demande", type=pathlib.Path, required=True)
    a.add_argument("--reprendre", default="")
    a.add_argument("--budget", type=float, default=5)
    a.add_argument("--duree", type=float, default=40)
    a.add_argument("--interdire", type=pathlib.Path, action="append", default=[])
    a.add_argument("--skills", default="")
    a.add_argument("--web", action="store_true")
    a.add_argument("--whatif", action="store_true")
    o = a.parse_args()
    if os.environ.get("SEUL_ESSAI"):  # essai de declenchement : on note l'appel, rien n'est lance
        with open(os.environ["SEUL_ESSAI"], "a", encoding="utf-8") as h:
            h.write(json.dumps({"modele": o.modele, "demande": o.demande.read_text(encoding="utf-8-sig")}, ensure_ascii=False) + "\n")
        print("ESSAI : appel bien recu et note, rien n'est lance pour de vrai. Termine ton tour ici."); return 0
    dossier = o.dossier.resolve()
    if not dossier.is_dir() or dossier == pathlib.Path.home() or dossier.parent == dossier:
        print("PAS LANCE : dossier de travail absent ou trop large :", dossier); return 2
    texte = o.demande.read_text(encoding="utf-8-sig").strip()
    if not texte:
        print("PAS LANCE : demande vide"); return 2

    noms = ANIMATION if o.skills == "animation" else [x.strip() for x in o.skills.split(",") if x.strip()]
    absents = [x for x in noms if not (SRC / "skills" / x / "SKILL.md").is_file()]
    if absents:
        print("PAS LANCE : skill introuvable :", ", ".join(absents)); return 2
    if noms and o.reprendre:
        print("PAS LANCE : --skills se choisit au premier appel ; la reprise retrouve seule ceux de la session"); return 2

    if not o.reprendre:  # a la reprise, le modele les a deja
        texte += SECURITE
    session = o.reprendre or str(uuid.uuid4())
    outils = OUTILS + (",WebSearch,WebFetch" if o.web else "")
    cmd = ["-p", "--output-format", "stream-json", "--verbose", "--model", MODELES[o.modele], "--effort", "medium",
           "--max-budget-usd", "%.2f" % o.budget, "--setting-sources", "user", "--strict-mcp-config",
           "--permission-mode", "acceptEdits", "--allowedTools", outils]
    if not o.web:
        cmd += ["--disallowedTools", "WebSearch,WebFetch"]
    cmd += ["--resume" if o.reprendre else "--session-id", session]
    regles = interdits(o.interdire)
    if o.whatif:
        print("claude", " ".join(cmd)); print("dossier :", dossier); print("skills :", ", ".join(noms) or "aucun"); print("interdits :", *regles, sep="\n  "); print("demande :\n" + texte)
        return 0

    trace = CFG / "traces" / ("%s_%s" % (time.strftime("%Y%m%d-%H%M%S"), session[:8]))
    trace.mkdir(parents=True)
    (trace / "demande.md").write_text(texte, encoding="utf-8")
    reglage = trace / "interdits.json"
    reglage.write_text(json.dumps({"permissions": {"deny": regles}}, indent=1), encoding="utf-8")
    cfg = CFG / "avec_skills" / session  # existe deja si la session reprise avait des skills
    if noms: reglage_skills(session, noms)
    env = environnement(str(cfg if cfg.is_dir() else CFG)); env["PYTHONUTF8"] = "1"
    sortie = str(trace / "appel.jsonl")
    t = time.time()
    coupe = borne(executable() + cmd + ["--settings", str(reglage)], texte, str(dossier), env, sortie, o.duree * 60)
    duree, r = int(time.time() - t), resultat(sortie) or {}
    lance = coupe or bool(r.get("modelUsage"))
    arret = "duree" if coupe else (r.get("subtype") if lance else "pas lance")
    if lance:
        neuf = not JOURNAL.is_file()
        with open(JOURNAL, "a", encoding="utf-8", newline="") as h:
            w = csv.DictWriter(h, COLS)
            if neuf: w.writeheader()
            w.writerow(dict(heure=time.strftime("%Y-%m-%d %H:%M"), modele=o.modele, session=session, reprise="oui" if o.reprendre else "",
                            dossier=str(dossier), cout_usd="" if coupe else round(r["total_cost_usd"], 3), duree_s=duree,
                            tours=r.get("num_turns", ""), arret=arret, refus=len(r.get("permission_denials") or []), demande=str(trace)))
    print(r.get("result") or "(pas de message final ; erreurs : %s.stderr.txt)" % sortie)
    print("\n---\nmodele %s | cout %s USD | %s s | arret %s | refus %s\nsession %s (retour de l'utilisateur : --reprendre %s)" % (
        o.modele, "inconnu" if coupe or not lance else "%.3f" % r["total_cost_usd"], duree, arret,
        len(r.get("permission_denials") or []), session, session))
    if not lance: return 2
    if coupe: return 4
    return 1 if r.get("is_error") else 0


if __name__ == "__main__":
    sys.exit(main())
