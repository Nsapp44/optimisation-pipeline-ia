# L'app refuse ou se comporte autrement que prévu

**Quand la lire** : `start_session` refusé, l'utilisateur au téléphone, passation due pendant qu'un agent tourne, dossier de départ faux, « Autocompact is thrashing ».

## 1. `start_session` refusé
L'app regarde seulement l'ORIGINE du tour : un message écrit par l'utilisateur. Son accord permanent (passation seul quand il est absent, 23/12) ne lève pas ce refus et n'autorise pas à le contourner.
- **Tour lancé par une notification d'agent, un hook (dont `boucle_compact`), un `<side-sessions-event>` ou une autre session** : ne pas tenter `user_asked`. Brief et SUIVI prêts et commités, carte si permise (ci-dessous), continuer le travail.
- **`user_asked` refusé** (« can't start sessions that way », télécommande) : si `cwd` était passé alors que la fille va dans le dossier de la mère, un nouvel essai sans `cwd`. Sinon pas définitif : réessayer à chacun de ses messages, même écrits du téléphone, ou il crée la conversation à la main. En attendant : SUIVI propre et commité, puis CONTINUER le travail dans la même conversation. Un refus n'est jamais une raison de s'arrêter, ni à contourner par un autre moyen.
- **Agent en cours** : lancer la nouvelle session AVANT de finir le tour de l'utilisateur, ou lancer le dernier agent au premier plan (`run_in_background: false`). Ne pas attendre sa notification. Pas d'agent long en fond avant une passation ; chaque consigne d'agent exige « rends le chemin absolu de chaque fichier écrit ».
- **Carte `own_initiative`** : jamais attendue si la télécommande est active (elle n'est pas affichée). Sinon une seule, pas une par tour (`initiation: "own_initiative"`, `prompt` = « Réponds "prête" et attends, sans lire ni outil. », reste du §3.5 du SKILL.md inchangé : un clic tardif ne doit pas lancer une mission périmée). Son clic crée la fille : la retrouver par `list_sessions`, puis reprendre au §3.6 du SKILL.md (mission à jour par `SendMessage`). Il écrit sans avoir cliqué : anti-doublon (§1.1), puis `user_asked`. Carte refusée aussi : le dire en une ligne et continuer. (Enchaînement non testé au 23/12.)
- Dans tous les cas : effacer le témoin de `~/.claude/passations/`, sinon une fille créée dans les 15 min recevrait l'ordre de supprimer sa mère.

## 2. Dossier de départ
- `use_worktree: false` depuis une session sur un worktree d'app peut démarrer la fille à la RACINE du dépôt : chemin absolu du worktree dans la mission, `cwd` contrôlé par `get_session`.
- La mission donne le dossier de LANCEMENT tel que `list_sessions` le donne, pas un sous-dossier de travail (sinon la nouvelle refuse pour « dossier différent »).
- Le hook se tait sans témoin valide, ou si son DOSSIER n'est pas le `cwd` réel : la fille se range d'après la mission (`ANCIENNES=`, `GROUPE=`). Ni témoin ni `ANCIENNES=` dans la mission = tâche confiée : elle ne se détache pas et ne supprime rien.

## 3. « Autocompact is thrashing »
`clear_session` sur la fille (garde dossier, modèle, effort), puis renvoyer la mission avec « lectures par extraits (`offset`/`limit`, `grep`), jamais en entier ».

## 4. CLAUDE.md du projet qui dit le contraire du skill
Ne pas le modifier : le signaler en une ligne.
