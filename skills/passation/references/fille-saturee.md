# Passation d'une FILLE saturée (19/12)

**Quand la lire** : une session `[F]` (lancée par une autre, mère encore vivante) vient de subir sa PREMIÈRE compaction ; ou une mère reçoit d'une de ses filles le message « saturée, passation prête ». Ne concerne pas la principale `[P]` (pour elle : §1 à §5 du SKILL.md, inchangés).

**Cas distinct de la bascule de principale (SKILL.md §3 et §4, CLAUDE.md « Sessions »)** : la principale reste la principale. Pas de `detach_session`, pas de renommage `[P]`, pas de témoin `passation`, et ce n'est PAS la nouvelle qui supprime l'ancienne : c'est la MÈRE. La remplaçante est nichée sous la mère ; propriétaire = la principale. Ce « pas de detach » vaut pour la fille saturée et sa remplaçante seulement ; les filles actives d'une mère qui fait SA passation sont mises en pause par elle (« prête ») avant `start_session`, puis recréées sous la NOUVELLE principale (`mere-avec-filles.md` §1, §3, §4) ; les détacher = repli seulement (`mere-avec-filles.md` §6).

## 1. La FILLE, dès sa 1re compaction (sans attendre la boucle)
1. Arrête ses agents et TOUTES ses tâches de fond (commandes Bash/PowerShell en `run_in_background`, Monitor, serveurs, scripts), une par une par id (`TaskStop`), n'en lance plus ; règle complète : §1.3 du SKILL.md.
2. Réécrit son `SUIVI.md` propre (§1 du SKILL.md : file des demandes, 🔄 précisée, « Maquette / artefacts en cours », prochain pas exact).
3. Commit local sur le worktree du chantier (`git status --porcelain` vide ; push `sauvegarde` si le remote existe, jamais `prod`).
4. Envoie UN seul `SendMessage` à sa mère (`parentSessionId` lu par `get_session("self")`, jamais de mémoire ; vide = fille héritée détachée : id de la principale reçu par `SendMessage`, noté en « Filles héritées » du SUIVI) : « saturée, passation prête, SUIVI = <chemin absolu>, worktree = <chemin absolu>, id = <son id complet `local_…`> ».
5. S'arrête : dernière ligne `FIN : saturée, passation rendue à la mère` (sinon le hook `finir_la_file` la relance). Elle ne crée pas elle-même sa remplaçante (c'est le rôle de la mère) et ne supprime rien.

## 2. La MÈRE : créer la remplaçante
- Outils en un `ToolSearch` (liste du §3.1 du SKILL.md). `list_sessions` d'abord (anti-multiplication).
- **Aucun témoin `passation`** dans `~/.claude/passations/` (type `tache` ou rien) : sinon le hook `rangement_fille.py` ordonne à la remplaçante de se détacher et de supprimer sa mère, c'est-à-dire la principale.
- `start_session` : titre `[F] …` dans l'appel (ou `set_session_title` dans le même tour), `context: "fresh"`, même modèle que la mère, `prompt` = la mission ci-dessous. Modèle ou effort visés (ceux de la fille saturée, sauf décision de l'utilisateur) différents de ceux de la mère : démarrage en 2 temps (« prête », SKILL.md §3.5), puis `set_session_model` / `set_session_effort`. Ensuite `get_session` : titre `[F]`, modèle, effort, `cwd`, et dire le résultat.
- **Démarrer DANS le worktree existant** (non revérifié depuis le 11/12) : chemin absolu du worktree de la fille saturée dans la mission (`cwd` de `start_session` seulement s'il diffère du dossier de la mère, SKILL.md §3.5) ; `use_worktree: false` peut démarrer à la racine du dépôt (test 08/11), `true` pourrait créer un AUTRE worktree (hypothèse, non testée). Dans les deux cas, contrôle du `cwd` par `get_session` ; écart = le dire à l'utilisateur (pop-up), ne pas laisser la remplaçante travailler ailleurs.
- **Refus de l'app** : `start_session` est refusé sur un tour déclenché par une autre session ou une notification (le message de la fille en est un). Repli : brief préparé et commité, le travail continue ; nouvel essai à chacun des messages de l'utilisateur, même du téléphone. Carte (« fille X saturée, remplaçante prête à lancer », `prompt` « prête ») hors télécommande seulement : en télécommande, aucune à attendre. Pas de boucle d'essais entre-temps.
- Mission (dans `prompt` ; après « prête » : `SendMessage`) : « lis <SUIVI> puis continue au Prochain pas exact ; tu es une fille `[F]` de remplacement : ne te détache pas, ne te renomme pas `[P]`, ne supprime aucune conversation ; rapports à ta mère. »
- L'id de la fille saturée va dans la « Liste cumulée à supprimer » du SUIVI de la MÈRE. Pas dans une section « Conversations à supprimer » lue par la remplaçante (le hook `anciennes_a_supprimer.py` lui demanderait de la supprimer) ; si le SUIVI est partagé, écrire « ne pas toucher (supprimée par la mère) » sur la ligne.

## 3. La MÈRE : supprimer la fille saturée
Seulement une fois le SUIVI relu par la remplaçante (elle a répondu / repris le prochain pas).
1. Contrôles : `git status --porcelain` vide dans le worktree (ou seulement des fichiers que la remplaçante est en train d'écrire, à lui faire confirmer).
2. **Agents ET tâches de fond qui traînent, AVANT toute suppression (19/12)** : lister les agents et tâches de fond de la fille saturée (commandes en `run_in_background`, Monitor, serveurs, scripts) et ARRÊTER ceux qui traînent (ex. un agent affiché « 5 min 30 » qui ne rend pas la main, 3 commandes de fond oubliées), par id (`TaskStop`), jamais en bloc ni par nom de processus. Depuis la mère : `send_message` à la fille (« liste agents/tâches/messages en file, `TaskStop` par id de tout ce qui tourne, réponds la liste »), réponse lue par `list_events` ; arrêt direct par la mère seulement si un outil le permet sur une autre session (non vérifié). Un agent dont le résultat compte encore : le dire, ne pas l'arrêter.
3. Puis un tour à la fille saturée : `send_message` « ok, aucun outil ».
4. Puis `delete_session(session_ids=[<id complet>])`, avec confirmation de l'utilisateur (carte ou pop-up). « still has live work » malgré 2 et 3 : un seul nouvel essai au tour suivant, pas de boucle (`refus-suppression.md` pour les autres causes : télécommande, client encore connecté).
5. **Refus du hook `garde_worktree.py`** (« Travail non fusionné dans master » : cas normal en plein chantier, le worktree a des commits hors master) : ne pas contourner, pas de fusion d'office. La fille saturée reste dans la liste cumulée, renommée « (à supprimer) », et la suite se décide par pop-up à l'utilisateur (fusion sur son OK, ou suppression à la main).
6. Vérifier après coup que le worktree existe toujours et que la remplaçante y est (`get_session`, `cwd`) ; sinon le dire tout de suite.

## Ce qui ne change pas
- Une fille ne supprime jamais sa mère ; seule la mère supprime ses filles.
- Une seule session écrit dans le worktree à la fois : la fille saturée est arrêtée avant que la remplaçante ne commence.
