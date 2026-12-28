# Codex comme exécutant / relecteur (pipeline 30 % Claude / 70 % Codex) — décidé 11/10/2026, changé le 11/10 au soir (Claude à 84 % de sa jauge)

À lire quand on confie du code, de la lecture, une recherche ou une revue à Codex (pas pour le dialogue image/CAO : voir SKILL.md).
Source de vérité des mesures : le SUIVI du projet.

> **Priorité (23/12/2026)** : `~/.claude/CLAUDE.md` gagne. Code = Sonnet seul d'abord, `architecte` après 2 échecs ; Codex sur du code, une relecture ou une enquête = **seulement sur demande de l'utilisateur** (16/11), sauf le **secours**, autorisé d'office (voir plus bas). Les parts Claude / Codex ci-dessous datent d'octobre : elles ne déclenchent rien seules.

## Principes
- **Décision l'utilisateur 16/10 (2 runs)** : par défaut Sonnet seul (meilleur rapport qualité/jauge). Codex seulement pour
  (a) analyse difficile (4,17 contre 3,0) et (b) code borné contrôlé par un correcteur automatique : dans ces cas PAS de
  « vérif Claude » derrière (le correcteur tranche), c'est ce qui rend la chaîne chère en jauge (+10 pts). Sans accès OpenAI :
  Sonnet seul ; `architecte` seulement aux déclencheurs (test rouge après 2 corrections, contradiction, bug profond).
  Plan de l'architecte : uniquement des commandes que la session peut lancer (pytest), avec plan de repli ; si une commande est
  refusée, Sonnet s'adapte au lieu de s'arrêter (0/5 deux fois pour ça).
- **Mesure grandeur nature 17/10 (n = 1)** : chaîne « Codex implémente
  (`executant`) puis UNE vérification Claude Sonnet sans agents » = 0,53 $ Claude, 7 échecs (= seuil de base), contre 2-3,4 $ pour
  Sonnet seul / + agents / Opus. Condition mesurée : la consigne dit à Codex (et à la vérification) d'**ADAPTER au nouveau contrat
  les tests existants que le plan contredit, sans les affaiblir, et de les lister** (avec « laisse-les rouges » : 20 échecs, même
  score que Sonnet seul). Consigne à Codex : commande pytest directe avec le python du venv (pas `bash pt.sh`, plante dans son bac à
  sable) ; « une réponse sans fichier modifié = échec » (sans cette phrase, 1 essai sur 2 n'écrivait rien). Codex seul sans
  vérification : non fiable (pollution d'état, rien d'écrit).
- **Un « plus », jamais une dépendance** : avant chaque étape Codex, tester (commande présente, connecté, quota). Sinon on saute
  l'étape et le pipeline Claude seul (lecteur, chercheur-web, executant, architecte) suffit.
- **Partage visé 30 % Claude / 70 % Codex (12/10 : OpenAI sous-utilisé, Claude surchargé ; équilibrer si l écart dépasse 15 points)**, images comptées à part (budget séparé, peu d'itérations, test de coût avant une série).
- **Chaîne de vérification (sans nouvel agent, un agent coûte 30-95 k au démarrage)** : 1) rapport de preuves de Codex ; 2) `testeur` lance les tests ; 3) zone fragile ou rapport vague → `chasseur-erreurs` (ou `securite-web`) sur les fichiers modifiés ; 4) Claude relit la diff ; sûr à plus de 80 % = validé, sinon Claude corrige seul (voir chaîne linéaire).
- **Claude orchestre et juge « en diagonale »** : rapport de preuves de Codex, diff survolé, un test ou une capture ciblés. Relecture
  plus poussée si le rapport est vague, si la zone est fragile (interface, données, sécurité) ou si un oubli est déjà arrivé.
- **Jamais accepter le code de Codex tel quel** (rendu mal intégré, 11/10). Le brief exige : relire les fichiers voisins et conventions,
  lancer code et tests, vérifier l'intégration, et rendre en tête « commandes lancées / non lancées » (en read-only ou sandbox
  Windows cassée « setup refresh had errors » il peut ne rien lancer : tout revérifier).
- **CHAÎNE LINÉAIRE (décidée et mesurée le 12/10, remplace les allers-retours qui « rendent fous » les deux)** : Codex fait UNE
  passe (analyse, relecture ou code), puis Claude vérifie/complète UNE fois, sans renvoi. Claude relit les lignes citées, ne
  rejette un constat qu'en le démontrant faux (pas sur un coup d'œil : D2 a perdu un point ainsi), liste ce qu'il n'a pas relu.
  Mesures sur un projet réel : Claude seul 3/5 ; allers-retours 2,5/5 ; chaîne astra medium 4/5 (+15 pts jauge 5 h) ; astra high 5/5 (+30 pts).
  Mesures du 12/10 faites avec `gpt-6-astra`, pas refaites depuis avec les modèles actuels.
- **Vérification après Codex (mesuré E2 : 1,53 $ au lieu de ~0,3 $)** : Claude vérifie lui-même, en lisant les lignes citées. Pas de
  `lecteur` ni d'`architecte` ensuite, sauf contradiction entre constats ou test échoué. Avant de rejeter un constat de timeout,
  vérifier l'option réellement activée (timeout configuré ≠ appliqué : ex. `throwOnRequestTimeout` absent dans ``).
- **Analyse / enquête / audit de code** (sur demande) : `cx.sh analyste` (6.2-sol medium). **xhigh : jamais** (12/10, 2× le coût pour
  ~1 bug de plus). Pas de Codex `lecteur` pour un gros audit de lecture : Claude direct (agent à partir de ~3 fichiers).
- **Écriture de code** : `executant` 6.2-sol low écrit (tâches bornées contrôlées par tests ; low = medium sur 5 exercices du 13/10, génération 6, non validé en général) ; `relecteur` (6.2-sol medium) relit ; Claude vérifie une fois.
- **Pas satisfait** : Claude ne renvoie pas à Codex en boucle. Il corrige seul ; si bloqué → `architecte` Claude (Opus) ; sur un gros
  chantier, même erreur 2 fois → agent Claude `relecteur` (Opus, lecture seule ; à ne pas confondre avec le rôle Codex
  `relecteur` de `cx.sh`). Un renvoi à Codex seulement exceptionnel (un seul).

## Rôles = nos agents : `<depot-pipeline>/outils/cx.sh <rôle> "<consigne>" [dossier]`
| Rôle | Réglage |
|---|---|
| lecteur | gpt-6-luna low, read-only |
| chercheur | luna low + `--search` |
| executant | gpt-6.2-sol low, workspace-write |
| visuel | gpt-6.3-astra high, workspace-write : SEULEMENT sur demande de l'utilisateur (quota lourd), pour maquette / UI / CSS / logo / animation ; sinon Opus medium (cx.sh refuse `executant` si la consigne est visuelle) |
| relecteur, analyste | gpt-6.2-sol medium, read-only |
| chasseur-erreurs, securite-web, seo | gpt-6.2-sol medium, read-only (texte des agents Claude du même nom) |
| secours | gpt-6.3-astra high, read-only, jamais xhigh (anciens noms `architecte` et `enqueteur` acceptés) |
Code = 6.2-sol (23/12) ; passer à `gpt-6.3-sol` le jour où `~/.codex/models_cache.json` le liste. Discipline de Codex installée dans `~/.codex/AGENTS.md`.

## Bug qui résiste : l'échelle, puis le secours
1. Sonnet medium, 2 essais. 2. `architecte` Claude (Opus). 3. Toujours bloqué : **secours**, sans demander à l'utilisateur. Pas d'agent `debug`.

`<depot-pipeline>/outils/cx.sh secours "<consigne>" <dossier>` : UNE passe, un avis en lecture seule. Consigne : but, fichiers, ce qui a été essayé, erreur exacte, ce qui sera vérifié, ce qu'est « fini ». En lecture seule, GPT lit les fichiers mais ne peut pas exécuter Git Bash : ses constats ne sont pas testés. Claude vérifie l'avis dans les lignes citées, puis corrige lui-même ; pas de renvoi en boucle. Testé le 23/12 : ~14 k tokens, moins de 2 min.
Indisponible ou quota épuisé (code de sortie non nul) : **le dire à l'utilisateur et continuer sans lui**.

## Usage technique
- 1 tâche = 1 session `codex exec`, `-m` explicite (le défaut de `~/.codex/config.toml` change : gpt-6.1-sol medium au 23/12). `resume` seulement pour corriger la même tâche.
  Session longue → nouvelle session + court .md (consigne, état, défauts). Un livrable par session. Sous-agents Codex : désactivés.
- Une seule chaîne de tests à la fois. Commande (Git Bash) :
  `codex exec --skip-git-repo-check -s workspace-write -c 'windows.sandbox="unelevated"' --json "<prompt>" < /dev/null`
  (`codex.cmd`, Node dans `C:/Program Files/nodejs`). Jamais d'identifiants.

## Tâches visuelles
**Règle dure (18/10)** : le visuel consomme beaucoup de quota Codex ; **par défaut on ne l'envoie PAS à Codex : Opus medium
(moins cher, sûr)**. Seulement si l'utilisateur le demande explicitement : toute tâche visuelle (maquette, UI, CSS, logo, animation)
va alors à `cx.sh visuel` (gpt-6.3-astra high, écriture), jamais à `executant` (sol low : un essai a fait glisser des éléments du visuel). Brief dans un
fichier avec les captures de référence ; `secours` = lecture seule, il ne peut rien modifier.
Codex en read-only écrit du code visuel sans le voir. Le brief donne : dimensions exactes, zone utile, polices, marges, palette
(fixer fond ET texte, pas de carte dans une carte), noms exacts des états/props existants, états transitoires à tester, « rendre le
fichier complet ». Boucle : Codex écrit → Claude applique + capture → défauts renvoyés à Codex. Tâche bornée (1 fichier) ≈ 4 min.
Normaliser les CRLF en fin. Images : skill `prompts-chatgpt-images`, validation de l'utilisateur avant de figer.

## Quota (OpenAI Plus)
- Fenêtres 5 h et hebdo partagées entre CLI, appli, Work, agents (le chat normal est à part). L'utilisateur utilise Codex aussi : mesurer en relatif.
- **Sonde fraîche** (`codex exec` d'une ligne) avant de lire une jauge (une sonde périmée a donné 99 % à tort). Budget +25 points
  depuis la jauge fraîche ; +10 à +12 pour un simple test. Équilibrer Claude/Codex si écart > 15 points.
- **Calibrage** : en fin de session « hard », viser ~10 % restant côté OpenAI (ni 0 %, ni 50 %).
- L'appli montre le % RESTANT, nos scripts le % UTILISÉ : toujours convertir pour l'utilisateur.
- Plus de quota : pipeline Claude habituel, images mises en pause (SUIVI.md : prompt, schéma, état) jusqu'au retour du quota.
