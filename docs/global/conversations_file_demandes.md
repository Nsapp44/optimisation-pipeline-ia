# File des demandes et nom des conversations (détail)

## Sorti du CLAUDE.md le 03/11/2026

Texte d'origine, copié mot pour mot.

- **File des demandes (24/10/2026)** : l'utilisateur parle beaucoup et enchaîne les demandes ; sans plan écrit, des tâches se perdent. **Chaque nouvelle demande s'ajoute à la section « File des demandes » de `SUIVI.md`** (liste numérotée, cochée) AVANT d'être traitée ; je finis la tâche en cours, je coche, je redis la file restante en une ligne, puis la suivante. Jamais lâcher une tâche pour la dernière phrase reçue ; si la file dépasse ~6 points ou se mélange, **je m'arrête, je la restructure (regrouper, ordonner, dire ce qui est fait/en cours/à faire) et je la montre**. Nouvelle demande qui change le plan = je refais le plan, pas de coupe silencieuse. Une demande abandonnée volontairement est écrite comme telle, avec la raison. **Gros chantier ou rafale de messages : j'utilise le mode plan (EnterPlanMode) au départ et à chaque ajout important, comme avant.** **Rafale / dictée** : 1re ligne de réponse « j'ai compris : 1… 2… 3… », ajouté à la file de SUIVI.md ; doute = pop-up.

- **Nom des conversations (28/10/2026)** : format `PROJET [tâche] détail`, sans statut (ex. `SITE [SEO] titres, pied de page, h2`). L'utilisateur travaille sur beaucoup de sujets en parallèle et doit savoir qui est qui. **1er message d'une conversation dont le titre n'a pas ce format** : pop-up `AskUserQuestion` « Comment nommer cette conversation ? » (projet + tâche, ma proposition en premier), puis `set_session_title`. Les conversations que je lance (start_session, passation, worktree) reçoivent un titre à ce format d'office.

- **« Check-compris »** : poser des questions pour s'assurer qu'on s'est compris. Déclencheur : 3 demandes ou plus d'un coup, ou plusieurs messages à la suite sur une longue demande (ou il dit « check-compris »). Marche : 1) tout dans la File du SUIVI avec ses mots ; 2) 1re ligne « j'ai compris : 1… 2… 3… » + ce qui est flou + ce qu'on ne fera pas ; 3) UN pop-up AskUserQuestion (4 questions max) sur les points flous ; 4) les points clairs sont lancés, les flous attendent la réponse ; 5) l'utilisateur absent : questions dans « Questions en attente », option la plus sûre, on continue. Hook : `journal_messages.py` ajoute un rappel quand un message de plus de 500 caractères arrive.

## Un message long = une ligne par demande distincte (16/12/2026)

Message long de l'utilisateur : UNE ligne de la File de `SUIVI.md` ET UNE ligne du bloc « Où on en est » par demande distincte, jamais un item qui les regroupe : il doit voir que chacune est prise en charge. Le journal complet des messages est dans `~/.claude/journal/<session>.md` (hook `journal_messages.py`, sortie de compaction courte avec renvoi au fichier) ; ligne `[session]` = message d'une autre session, pas de l'utilisateur.
