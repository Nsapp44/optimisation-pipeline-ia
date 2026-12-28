# `delete_session` refusé : que faire

**Quand la lire** : la suppression d'une ancienne conversation répond « skipped », « still has live work », ou un hook la bloque.

Principe : garder l'id dans « Conversations à supprimer » du SUIVI, un essai par fin de tour, jamais de boucle. La nouvelle continue son travail pendant ce temps.

## 1. Causes, dans l'ordre à vérifier
1. **Mère encore ouverte à l'écran ou encore en tour** : dire à l'utilisateur « clique sur la nouvelle » (la carte n'aboutit pas tant qu'il regarde l'ancienne), réessayer au tour suivant.
2. **Télécommande** : `get_session` sur l'ancienne ; `remoteControlActive: true` → `set_remote_control(session_id=<id>, enabled=false)`. Marche depuis une autre session (retour `remoteControlState: "off"`, l'app peut demander l'approbation de l'utilisateur). La coupure seule ne garantit pas la suppression.
3. **Agent ou tâche de fond fantôme** (la cause réelle la plus fréquente), même avec `isRunning: false` : procédure §2.
4. **Client Remote Control encore connecté ou message en file** : §2, puis pop-up.
5. **Hook `garde_worktree.py`, « travail non fusionné dans master »** : normal en plein chantier. Ne pas contourner, pas de fusion d'office : pop-up à l'utilisateur (fusion sur son OK, ou suppression à la main).

## 2. Faire le ménage dans une AUTRE session
1. `send_message` (ou `SendMessage`) à l'ancienne : « liste agents, tâches de fond et messages en file ; inutiles = `TaskStop` par id ; importants = le dire ; réponds la liste ».
2. `list_events` pour lire sa réponse.
3. Nouveau message : « ok, aucun outil » (un tour vide).
4. `delete_session` avec l'id complet.

Toujours par id, jamais par nom de processus. Un agent dont le résultat compte encore : le dire, ne pas l'arrêter.

## 3. Toujours refusé
- Pop-up à l'utilisateur : fermer l'ancienne à l'écran et sur le téléphone, ou la supprimer à la main. Sinon message à la session qui a lancé la passation (`parentSessionId` noté, jamais un id écrit en dur).
- L'id reste au SUIVI, et passe dans la mission de la passation suivante (`ANCIENNES=`) : une seule suppression groupée.
- Suppression non vérifiée dans un tour lancé par un hook, sans mot de l'utilisateur : en cas de refus, reprise au tour suivant.

## 4. Après coup
- Des commits validés mais pas en ligne n'empêchent pas la suppression : ils sont listés dans la mission.
- L'utilisateur reparle à la mère : elle vérifie par `list_sessions` que la nouvelle est dans son groupe, la range par id sinon, et le renvoie dessus.
- Montrer la liste exacte de ce qui part (titre + groupe), jamais « il y en a N ».
- Doublon ou orpheline sans groupe : corriger (`move_sessions`, `set_session_title`) ou le dire en tête du rapport.
- Le menu de l'utilisateur diffère de `list_sessions` : menu pas rafraîchi, le lui dire. On s'appuie sur l'id, jamais sur le titre.
- S'il demande « on supprime ? » en route : répondre tout de suite (oui/non + raison) et lancer la demande.
