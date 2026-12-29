---
name: passation
description: "À lancer quand l'utilisateur dit « passation », « nouvelle conversation », « change de conv », « end of », en fin de lot, ou quand une conversation est trop lourde (compactions en boucle, fille [F] saturée). Vérifie SUIVI.md, crée la nouvelle conversation (bon modèle/effort, brief « lis SUIVI.md et continue ») puis, une fois l'utilisateur passé sur la nouvelle, supprime l'ancienne sur son oui (jamais archiver : ça garde la place)."
---

# Passation

**Mère** = l'ancienne, qui lance ; **fille** = la nouvelle. Jamais faite par un agent.
Références, à lire au cas indiqué : `~/.claude/skills/passation/references/`.

## 0. Quel cas ?
- **Principale `[P]` sans fille** (ni dans `list_sessions`, ni en « Filles héritées » au SUIVI) : §1 à §4.
- **Principale avec des filles**, accrochées ou héritées : `mere-avec-filles.md` d'abord, puis §1 à §4.
- **Fille `[F]` saturée** (dès sa 1re compaction), ou mère prévenue par elle : `fille-saturee.md` SEULEMENT. La mère crée la remplaçante et supprime la saturée ; ni détachement, ni `[P]`, ni témoin.
- Deux chantiers dans une conversation, ou deux sessions sur un même site : `chantiers-paralleles.md`.

`[P]` = principale seulement ; `[F]` = toute session lancée par une autre, dès le lancement. Tâche confiée ou `fork` (petite question) ≠ passation : la fille ne se détache pas et ne supprime rien, sa mère la supprime à la fin.

**Quand** : l'utilisateur le demande ou dit qu'il part, boucle signalée par le hook, ou lot fini. La taille du contexte seule n'est pas un motif. Autorisée d'avance, ne pas la faire confirmer.

## 1. Conditions (sinon rester ici et dire ce qui manque)
1. Charger les outils (§3.1), puis **anti-doublon** : `list_sessions`. Suite plus récente = ne rien créer, « passation déjà faite : [titre](#id), va dessus ».
2. Lot fini ou arrêté proprement ; script de non-régression vert s'il existe.
3. **Ménage** : lister ce que la session et ses agents ont lancé (agents, `run_in_background`, Monitor, serveurs, Blender, ffmpeg) ; `TaskStop` par id ; processus resté vivant = son PID, jamais par nom. Résultat encore utile : le dire, ne pas l'arrêter. Rapport : « tâches de fond : aucune / arrêtées (ids) / laissées (raison) ».
4. **`SUIVI.md` réécrit propre** : décisions et leur pourquoi, OK validés, ce qui n'a pas marché, **prochain pas exact**, et deux sections obligatoires :
   - **File des demandes** : numérotées, ses mots, ✅/🔄/⬜/❓ ; 🔄 = où on s'arrête, prochain geste.
   - **Maquette / artefacts en cours**, même « aucune » : chemins de la maquette en cours et de la dernière validée, slugs des Artifacts (lesquels vivants), captures, essais en cours.
   - Un « validé » n'en sort que s'il est dans `DERNIERE_VERSION.md` (`rangeur` d'abord).
5. **Git** : `rangeur` (s'il y a un OK ou des fichiers à ranger), PUIS skill `git-propre` par le fil principal : `python ~/.claude/skills/git-propre/git_propre.py "<dossier>" ["<mes fichiers>"]`. Pas de passation tant que ce n'est pas VERT ou chaque reste expliqué en une ligne (rapport + SUIVI). Push : `sauvegarde` d'office si le remote existe, **jamais `prod`**. Pas de fusion dans master sans OK. Commit impossible : `git diff` en `.patch` + liste des non suivis dans les notes partagées, chemin dans la mission.

## 2. Modèle et effort de la fille
- **Sonnet medium** par défaut. **Opus medium** si une maquette est dans le prochain pas OU les demandes ouvertes (même en 2e étape), ou gros chantier d'architecture (ultracode : jamais sur Sonnet ; seulement si énorme, trop gros pour une conversation (le rappeler), puis redescendre et le dire). High sur demande de l'utilisateur ; **jamais max**. Tâche Opus finie = une passation vers Sonnet medium : l'écrire dans la mission.
- **Maquette = toujours une nouvelle conversation**, « [maquette] » dans le titre.
- L'utilisateur présent et choix pas fait : un seul pop-up. Sinon décider et le dire.
- L'app refuse de créer dans un autre modèle, et une session ne change pas le sien : créer dans le MÊME modèle, puis la mère règle la fille. Refus = pop-up (ou il choisit au menu ; dernier recours : agent `architecte`).

## 3. Création, par la mère, dans l'ordre
1. **Outils, en un seul `ToolSearch`** (déjà fait au §1) : `select:mcp__ccd_session__start_session,` puis, préfixe `mcp__ccd_session_mgmt__` : `get_session, list_sessions, set_session_title, set_session_model, set_session_effort, set_remote_control, detach_session, delete_session, clear_session` ; et `mcp__ccd_sidebar__move_sessions`.
2. `get_session("self")` : noter id `M`, groupe, `cwd`. `remoteControlActive: true` : essayer `set_remote_control(false)` sur soi, le noter au SUIVI ; refus = le dire à l'utilisateur.
3. **Dossier de la fille** = worktree du chantier (noté au SUIVI), dans le dépôt du PROJET, même si la mère tourne ailleurs.
4. **Témoin** `~/.claude/passations/<M>.json`, juste avant de créer : `{"type":"passation","GROUPE":"<id du groupe ou vide>","DOSSIER":"<dossier de lancement de la fille, avec / >"}`. Lu par un hook (15 min). Création refusée : l'effacer.
5. `start_session` : `initiation: "user_asked"`, `context: "fresh"` (jamais `fork`), `cwd` SEULEMENT si ce dossier diffère du tien, `use_worktree` comme ici, `title` = `[F] PROJET [tâche] détail`, `model` = le sien, `effort`, `background` (≥ 80 car. : projet, objectif, état), `prompt` = la mission (étape 9) ; si modèle ou effort à changer (§2), ou carte après refus (§5) : « Réponds "prête" et attends, sans lire ni outil. »
6. Si à changer : `set_session_model`, `set_session_effort`.
7. `get_session` sur elle : titre `[F]`, modèle, effort, `cwd` RÉELS comparés au prévu, corrigés, dits (« fille : <modèle> <effort>, conforme / corrigé »). `cwd` faux = le dire à l'utilisateur.
8. **Seulement maintenant**, `M` et les ids en attente (complets, `local_…`) dans « Conversations à supprimer » du SUIVI. Un hook les rappelle : id à garder = « ne pas toucher » sur la ligne.
9. **Mission** (étape 5 ; après « prête » : `SendMessage`) :
   ```
   Tu reprends en principale <chantier>. ANCIENNES=<ids complets> (« [F] … (à supprimer) »)
   GROUPE=<id ou vide> DOSSIER=<dossier de lancement> WORKTREE=<chemin absolu>
   D'abord : skill `passation` §4 (rangement). Puis lis SUIVI.md et CLAUDE.md, continue au « Prochain pas exact », ne refais pas ce qui est validé. Supprime la note de passation une fois lue.
   Pas dans le SUIVI : <2-3 lignes>
   Gros chantier : `relecteur` avant de figer, avant « fini », à la même erreur 2 fois.
   Fichiers > 30 Ko : par extraits (offset/limit, grep), jamais en entier.
   ```
10. Se renommer (`"self"`) `[F] <titre sans [P]> (à supprimer)`. Refus : le dire.
11. Finir : « nouvelle conversation créée : [titre](#id), clique dessus, ne reste pas ici » ; résumé de `git_propre.py` en clair (« N commits validés pas en ligne » / « rien ») ; « Session supprimable : oui/non, raison ». La mère ne supprime rien et n'écrit plus dans le dépôt.

## 4. La fille
**A. Rangement, AVANT de lire SUIVI.md** (outils du §3.1 + `unarchive_session`, `mcp__ccd_sidebar__list_groups`) :
1. `get_session("self")` : NOTER `parentSessionId` (le détachement l'efface) et le modèle.
2. `detach_session("self")`, puis se renommer `[P] …`.
3. `move_sessions(["self"], GROUPE)`, même si le groupe semble bon (le détachement le vide). GROUPE vide = sauter. **Jamais `set_pinned`** (sort du groupe).
4. Contrôle : `list_groups` + `get_session("self")` = bon `group.id`, sinon refaire 3 ; `list_sessions` = en haut du groupe, sinon pop-up. Alors écrire « rangée : oui/non, groupe X, en haut : oui/non ».
5. Maquette dans la file : titre sans « maquette » = se renommer et le dire ; pas en Opus medium = le dire en tête et s'arrêter sans maquetter.

**B. Reprise** : SUIVI (File, Maquette), puis la 🔄, sans rien redemander. Rouvrir la maquette existante ; la chercher (SUIVI, `DERNIERE_VERSION.md`, `list_artifacts`) avant d'en refaire une. Vérifier le disque avant de relancer un agent.

**C. Suppression de la mère, en fin de 1er tour** :
1. **Preuve** : `parentSessionId` noté = `M` du SUIVI = `M` de la mission ; sinon pop-up, rien de supprimé. Jamais par le titre.
2. **Ne pas supprimer, et le dire**, si : une AUTRE session active a le même `cwd` ou encore cette mère pour parent (`list_sessions`) ; détachement refusé ; ancienne active ou épinglée ; résumé git non rendu (le lancer soi-même) ; fichiers non commités sans `.patch` ; doute.
3. **OK de l'utilisateur obligatoire.** Présent : pop-up au 1er tour où il répond, une fois le SUIVI repris, « Supprimer l'ancienne conversation maintenant ? » (Oui d'abord), avec titre + groupe. Absent : pas de pop-up, la carte de `delete_session` attend son clic, qui vaut OK ; continuer le travail.
4. Sur chaque ancienne : `set_remote_control(<id>, enabled=false)`, ménage de ses tâches de fond, puis UN `delete_session(session_ids=[toutes])`.
5. « Not found » avec l'id complet = déjà faite. **« Skipped », « live work », hook qui bloque, ménage à distance** : `refus-suppression.md` ; garder l'id, un essai par fin de tour, sans boucler.
6. Fin : `list_sessions` sans ces ids ; `get_session("self")` : archivée = `unarchive_session("self")`, groupe perdu = refaire A3-A4 ; alors seulement vider la section du SUIVI et mettre `"utilise": true` au témoin.

Chaque rapport de la fille finit par « anciennes restantes : aucune / liste + raison ». Ne supprimer que ce qu'une passation a REMPLACÉ. Le travail n'attend pas la suppression.

## 5. Refus de l'app, mode autonome
- **`user_asked` : dans un tour lancé par un message écrit de l'utilisateur ; le réessayer à chacun, même du téléphone.** Autre tour ou refus : SUIVI propre et commité, puis **CONTINUER ici** : un refus n'arrête jamais, ne se contourne pas. Carte `own_initiative` : UNE ; aucune à attendre en télécommande (pas affichée). Agent en cours, dossier faux, « thrashing » : `refus-app.md`.
- **L'utilisateur absent (accord permanent du 23/12) ou autonome** (« fonce », boucle) : « Quand » du §0 rempli = la lancer seul, mêmes étapes, aucun pop-up, on le dit après. Ne couvre pas la suppression de l'ancienne : son OK reste obligatoire (§4 C3).

Ce skill ne se modifie que depuis PIPELINE.
