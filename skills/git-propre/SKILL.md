---
name: git-propre
description: Contrôle « rien ne traîne dans git ». À exécuter par le FIL PRINCIPAL (jamais par un agent) juste après rangeur, à la fin de chaque lot ou tâche, et avant toute passation (le skill passation l'appelle). Commite ses fichiers sur le worktree du chantier, ne fusionne dans master local que sur OK de l'utilisateur, pousse la sauvegarde privée, puis un script constate ; code non nul = passation bloquée. À utiliser dès qu'on s'apprête à dire « fini », « rangé », « propre » ou à changer de conversation.
---

# Git propre (fin de tâche et passation)

C'est le fil principal qui fait le git, pas un agent. Même ordre en fin de tâche et en passation.

## 1. Rangeur d'abord
- `rangeur` lancé au PREMIER PLAN (pas en fond) ; attendre son retour avant la suite.

## 2. Gestes permis (les siens seulement)
- Commit de SES fichiers : `git add "<fichier>"` un par un, jamais `git add -A` ni `.` dans un dossier partagé.
- Fusion du worktree DU CHANTIER dans master LOCAL seulement sur un OK de l'utilisateur (sans OK : on reste sur le worktree, rien n'est fusionné) ; tag `valide-AAAA-MM-JJ-<sujet>` comme rangeur 5 bis, sauf si rangeur l'a déjà fait.
- Avant la fusion, contrôle « fichiers communs » : `git diff --name-only master...<br>` croisé avec le même diff de chaque autre worktree ou branche de chantier du même dépôt ; intersection non vide = pop-up `AskUserQuestion` avant de fusionner.
- Fusion faite là où master est déjà extrait (dossier principal), jamais de `checkout`/`switch` dans un dossier partagé.
- Pas de `git worktree remove` ni de `git branch -d` sans fusion validée par l'utilisateur ; même après, seulement si `git log master..<branche>` est vide et que le chantier est fini (jamais `-D`, jamais `--force`).
- Conflit de fusion : ne rien forcer, `git merge --abort`, pop-up `AskUserQuestion` à l'utilisateur ; la branche est gardée et listée dans le rapport.
- Branches et worktrees d'autres chantiers : listés et expliqués, jamais fusionnés ni supprimés.
- Rappel : un worktree persistant par chantier (celui de l'app, jamais `git worktree add` à la main), noté dans `SUIVI.md` ; les commits se font dessus au fil de l'eau, aucun commit laissé à faire.

## 3. Constater
```
C:/Python314/python.exe ~/.claude/skills/git-propre/git_propre.py "<dossier>" ["<mes fichiers>" ...]
```
- Aucun fichier = mode strict (dossier entièrement à soi).
- Avec fichiers (ceux que CETTE session a écrits, guillemets s'il y a un espace) : seuls ces fichiers comptent ; l'avance de la branche courante est une info (« en attente d'OK de l'utilisateur », rouge en strict) ; le reste est listé « Pas à moi », sans rendre rouge.
- Chemin du script en entier (pas de `~` sous PowerShell) ; pas de `| Select-Object -First` (fausse le code).
- Le script ne modifie rien ; il rend la liste exacte de ce qui reste.

## 4. Résultat
- `GIT PROPRE : VERT` (code 0) attendu. Rouge (code 1) : refaire l'étape 2 puis relancer.
- Passation bloquée tant que ce n'est pas VERT, sauf si chaque reste est expliqué. Reste impossible à ranger (conflit, pas à soi) : une ligne par reste dans le rapport ET dans `SUIVI.md`, et l'utilisateur tranche.
- Code 2 (`ERREUR`) : recopier la ligne telle quelle, ne jamais conclure « propre » : le contrôle n'a pas eu lieu.

## 5. Interdits
- `git push` : remote `sauvegarde` (dépôt privé `<Projet>-Dev`) poussé d'office s'il existe (master local + branche du worktree), après `gh repo view <dépôt de git remote get-url sauvegarde> --json isPrivate` = `true` (sinon pas de push, pop-up) ; remote `prod` seulement quand l'utilisateur dit « on pousse en prod / on met en prod » ; aucun autre push.
- `git reset`, `git stash`, `git checkout`/`switch` vers la branche d'un autre, `git branch -D`, `git worktree remove --force`.
