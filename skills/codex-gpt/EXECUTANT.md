# Codex comme exécutant / relecteur (facultatif)

À lire quand on confie à Codex du code, une relecture ou une enquête (pour les images : [`SKILL.md`](SKILL.md)).

## Quand
- Code = Sonnet seul d'abord, `architecte` après 2 échecs. Codex sur du code, une relecture ou une enquête : **seulement sur demande de l'utilisateur**.
- Exception, le **secours** : Sonnet (2 essais) puis `architecte` n'ont pas débloqué un bug. UNE passe d'avis en lecture seule, sans demander.
- **Un « plus », jamais une dépendance** : avant chaque étape, vérifier que Codex est présent, connecté et qu'il reste du quota ([`CODEX_OPTIONNEL.md`](../../docs/CODEX_OPTIONNEL.md)). Sinon, le dire et continuer avec Claude seul.

## Comment
- **Chaîne linéaire** : Codex fait UNE passe, puis Claude vérifie UNE fois, sans renvoi en boucle. Claude corrige lui-même ce qui reste.
- **Jamais accepter le code de Codex tel quel.** La consigne exige : relire les fichiers voisins et les conventions, lancer le code et les tests, et rendre en tête « commandes lancées / non lancées ». Une réponse sans fichier modifié est un échec pour une tâche de code.
- Un test existant que le plan contredit est signalé, jamais affaibli.
- Une tâche = une session, un livrable. Jamais d'identifiants dans la consigne.

## Rôles : `<depot-pipeline>/outils/cx.sh <rôle> "<consigne>" [dossier]`
| Rôle | Usage |
|---|---|
| `lecteur`, `chercheur` | lire, chercher sur le web (lecture seule) |
| `executant` | écrire une tâche bornée, contrôlée par des tests |
| `visuel` | maquette, interface, logo, animation : seulement sur demande de l'utilisateur |
| `relecteur`, `analyste` | relire ou enquêter (lecture seule) |
| `chasseur-erreurs`, `securite-web`, `seo` | reprennent le texte des agents Claude du même nom |
| `secours` | avis de dernier recours (lecture seule) |

Les modèles et l'effort de chaque rôle sont écrits dans [`cx.sh`](../../outils/cx.sh), modifiables par les variables `CX_M_<RÔLE>`. La discipline de Codex est dans [`AGENTS.md`](../../AGENTS.md) (à copier dans le projet ou dans `~/.codex/AGENTS.md`).

## Secours
Consigne : but, fichiers, ce qui a été essayé, erreur exacte, ce qui sera vérifié, ce qu'est « fini ». En lecture seule, ses constats ne sont pas testés : Claude vérifie l'avis dans les lignes citées, puis corrige lui-même. Indisponible ou quota épuisé (code de sortie non nul) : **le dire à l'utilisateur et continuer sans lui**.

## Usage technique
- 1 tâche = 1 session `codex exec`, `-m` explicite (le défaut de `~/.codex/config.toml` peut changer). `resume` seulement pour corriger la même tâche. Session longue : nouvelle session + court .md (consigne, état, défauts).
- Une seule chaîne de tests à la fois. Commande (Git Bash, Windows) :
  `codex exec --skip-git-repo-check -s workspace-write -c 'windows.sandbox="unelevated"' --json "<prompt>" < /dev/null`
- En lecture seule ou avec un bac à sable en échec, Codex peut ne rien lancer : tout revérifier.

## Variables de `cx.sh` (toutes facultatives)
- `CX_AGENTS_DIR` (défaut `$HOME/.claude/agents`), `CX_LOG` (défaut `$HOME/.cx_tokens.log`), `CX_NODE_DIR`, `CX_WIN_SANDBOX` (`none` hors Windows), `CX_BIN` (défaut `codex`).
- `CX_MAX_PARALLEL` (défaut 3), `CX_LOCK_DIR` (défaut `${TMPDIR:-/tmp}/cx-locks`), `CX_LOCK_WAIT` (défaut 600 secondes).

## Tâches visuelles
- Par défaut, pas de visuel à Codex ; seulement si l'utilisateur le demande, via `cx.sh visuel`, jamais `executant`. Brief dans un fichier avec les captures de référence ; `secours` ne peut rien modifier.
- Le brief donne : dimensions exactes, zone utile, polices, marges, palette (fixer fond ET texte, pas de carte dans une carte), noms exacts des états et props existants, états transitoires à tester, « rendre le fichier complet ». Codex écrit, Claude applique et capture.
- Normaliser les fins de ligne (CRLF) à la fin. Images : skill `prompts-chatgpt-images`, validation de l'utilisateur avant de figer.
