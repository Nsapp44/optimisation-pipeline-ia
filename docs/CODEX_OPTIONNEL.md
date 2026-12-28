# Codex optionnel : mode Claude seul / mode Claude + Codex

Ce pipeline marche avec Claude Code seul. Codex (OpenAI) est un plus facultatif : aucune étape ne doit en dépendre.

## Deux modes
| Mode | Quand | Ce qui change |
|---|---|---|
| **Claude seul** (défaut) | Codex absent, non connecté, quota épuisé, ou non demandé | Tout passe par les agents `agents/` ; les recettes réservées à Codex (images par GPT, relais `cx.sh`) sont sautées ou faites par Claude, et le rapport le dit |
| **Claude + Codex** | Codex branché : images d'office et secours sur un bug ; code, relecture ou visuel seulement sur demande de l'utilisateur | `outils/cx.sh <rôle> "<consigne>" <dossier>` fait la passe ; Claude vérifie UNE fois (tests, diff) ; skills `codex-gpt` et `prompts-chatgpt-images` utilisables |

## Vérifier si Codex est branché
Toute étape qui échoue = mode Claude seul, jamais une erreur bloquante.
1. L'exécutable existe : `command -v codex` (PowerShell : `Get-Command codex`).
2. Connexion : `codex login status`.
3. Appel réel : `bash outils/cx.sh lecteur "réponds OK" .` (depuis le dossier de ce dépôt ; une erreur de quota ou de connexion = inutilisable pour l'instant).

## Règles
- Codex non disponible : le dire en une ligne, puis continuer en mode Claude seul. Un travail réservé à Codex (images) n'est jamais remplacé en silence : on prévient l'utilisateur.
- Les sorties de Codex ne sont jamais acceptées telles quelles : Claude les relit une fois.
- Les noms de modèles de `cx.sh` sont ceux du compte de l'auteur à un moment donné ; les surcharger avec `CX_M_*` si besoin.
- Détails du réglage : `docs/global/codex_illustrations.md`, `skills/codex-gpt/`.
