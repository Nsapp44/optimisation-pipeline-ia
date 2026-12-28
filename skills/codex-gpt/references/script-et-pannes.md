# Script d'appel, pannes, coût, modèles

Quand la lire : première installation dans un projet, appel en erreur, fichier non écrit, série d'appels, itération sur une image, coût, choix entre modèles.

## Le script `_codex\appel.ps1`
- Il assemble fiche + tâche, joint les images, lance `codex.cmd exec`, écrit la réponse (`rep_<Nom>.txt`), le journal (`log_<Nom>.txt`) et copie le PNG dans `ref\`.
- Paramètres : `-Tache`, `-Nom`, `-Fiche`, `-Images`, `-Modele`, `-Image`. **`-Docs` n'existe dans aucune copie** : coller l'extrait utile dans le fichier de tâche (chaque Ko part en tokens GPT à chaque appel).
- `-Images` : liste séparée par des virgules, le script la découpe.
- `-Fiche` : chemin relatif à `_codex\` ; pour une fiche ailleurs, remonter par `..\..\`.
- `-ExecutionPolicy Bypass` vaut pour ce processus seul ; sans lui, PowerShell bloque `appel.ps1`.



Copie sans accents corrects : ajouter `$OutputEncoding = New-Object Text.UTF8Encoding $false` avant l'envoi à `codex.cmd`, ou écrire la tâche en anglais sans accent.

## Appel à la main
- `codex.cmd` (pas `codex` : PowerShell bloque les `.ps1`). PATH : `$env:Path += ";C:\Program Files\nodejs;$env:APPDATA\npm"`.
- Consigne par l'entrée standard (`-`), `-i` pour une image, `-m` pour le modèle de l'agent (pas celui de l'outil d'image), `-o fichier.txt` pour la réponse. Relire avec `Get-Content -Encoding UTF8`.
- Images générées : `~/.codex/generated_images/<session>/`.
- `codex exec` hérite de `~/.codex/config.toml` (modèle, effort) : un effort élevé peut tourner sans qu'on le sache. Relever « reasoning effort » en tête du journal. Effort `medium` recommandé pour 6.3-astra. `-c model_reasoning_effort=…` est déprécié depuis 0.175 (préférer `config.toml`) ; il marche encore en 0.177.4 (testé le 23/12), `cx.sh` s'en sert.
- Itérer sur la même image sans tout redire : `codex.cmd exec resume --last`. Impossible après un appel `--ephemeral` (cas de certaines copies du script) : rejoindre alors l'image avec « Edit the attached image ». Autre tâche = autre session.
- Mode persistant (24 h) : non.

## Lecture et écriture des fichiers
- Par défaut, bac à sable en lecture seule : « saving blocked » ou « rejected: blocked by policy » ne concerne que la copie, le PNG reste dans `generated_images`.
- GPT doit écrire un fichier (GIF, MP4) : option `-s workspace-write`, dans une variante `appel_ecrit.ps1` du script. Bloquée le 10/10 (0.162), écriture réussie le 18/11 (0.170) : vérifier que le fichier existe.
- Ne jamais passer au contournement total (`--dangerously-bypass-approvals-and-sandbox`) pour ça.

## Pannes
| Signe | Cause, geste |
|---|---|
| « Model metadata not found » | Codex trop vieux pour le modèle (6.3-astra demande 0.177 ou plus). `codex.cmd --version`, puis `npm.cmd install -g @openai/codex@latest` |
| « usage limit … try again at HH:MM », réponse vide | quota (déjà vu après ~5 appels Astra en 1 h) : le dire, attendre l'heure |
| réponse vide sans message | lancé avec `&` : le processus s'est arrêté avec le shell |
| mauvais PNG copié | deux appels d'image en même temps |
| non connecté | `codex.cmd login status` ; c'est l'utilisateur qui se connecte |

## Série d'appels
- Images : l'une après l'autre, un `Start-Process … -PassThru` + `Wait-Process` par appel.
- Texte seul : deux appels en parallèle possibles, trois au plus. Avec le script à verrou, ils passent quand même un par un.

## Coût
- ~14 à 30 k tokens GPT par appel avec image (estimation, non confirmée par un compteur) ; texte seul, bien moins. Relever le quota avant et après un lot, le remonter à la conversation PIPELINE.

## Choix entre modèles
- Liste à jour : `~/.codex/models_cache.json`. Au 23/12, Codex 0.177.4.
- Le choix est dans `SKILL.md` (23/12). 6.3-astra : texte et image testés le 14/12. Autres replis testés : 6.1-sol, 6.1-terra.
- Test du 18/11, même scène simple : 41 à 56 s par image, pas de différence visible entre 6.2-astra, 6.2-sol, 6.1-sol et 6.1-terra. GIF et MP4 : `gif-mp4.md`.
