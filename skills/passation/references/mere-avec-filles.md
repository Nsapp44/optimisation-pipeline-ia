# Passation d'une PRINCIPALE qui a des filles accrochées (19/12 ; règle du 20/12, partiellement testée le 20/12, ordre corrigé à rejouer)

**Quand la lire** : la `[P]` qui va faire sa passation (§1 à §5 du SKILL.md) a des filles `[F]` encore dans `list_sessions` : lancées par elle, ou héritées (section « Filles héritées » du SUIVI, même déjà détachées). Aucune fille vivante = ne pas lire. Fille saturée dont la mère reste = `~/.claude/skills/passation/references/fille-saturee.md`.

**Principe** : la passation ne change pas (§1 à §5 du SKILL.md). Les filles restent TOUJOURS accrochées sous la principale. **Ordre (20/12)** : 1) la mère prévient CHAQUE fille ; 2) crée la nouvelle `[P]` SANS les détacher ; 3) la nouvelle crée chaque remplaçante sous elle ; 4) l'ancienne fille envoie son état à sa remplaçante (« reçu, repris ») ; 5) alors seulement l'ancienne mère supprime ses filles ; 6) puis est supprimée EN DERNIER. Détacher = repli seulement (§6).

## 1. La MÈRE, avant `start_session` : trier, prévenir CHAQUE fille
Pour chaque fille (`list_sessions`, ids complets `local_…`) :
- **Finie** : clôturée MAINTENANT par la mère : rapport relu (extrait clé au SUIVI), ménage §1.3 du SKILL.md, tour « ok, aucun outil », `delete_session` par id. Refus : id gardé dans la « Liste cumulée à supprimer ».
- **Travail restant, en cours OU au repos** : `SendMessage` « passation en cours : arrête agents et tâches de fond, SUIVI réécrit propre, commit, réponds "prête" (chemin absolu du SUIVI, worktree) et arrête-toi (`FIN : pause, passation de la principale`) ; tu recevras l'id de ta remplaçante pour lui envoyer ton état ; ne supprime rien ». La mère ATTEND chaque « prête », même au repos (+ `git status --porcelain` vide dans son worktree) : pas de `start_session` avant. « Prête » reçu sur un tour lancé par une autre session (`start_session` refusé) : la mère dit « filles en pause », propose la carte hors télécommande seulement (SKILL.md §5), continue son travail et lance au message suivant de l'utilisateur, même du téléphone.
- **Impossible à arrêter** (résultat long attendu, pas de « prête » après un rappel) : repli §6.
- Doute sur l'état : `get_session` + `list_events` ; toujours flou = pop-up à l'utilisateur, pas de suppression.

**Liste « Filles à recréer »**, au SUIVI ET dans la mission de la nouvelle, une ligne par fille : id complet, titre, SUIVI (chemin absolu), worktree, `cwd`, modèle, effort, prochain pas.

**Verrou sur l'ancienne mère** (sinon la nouvelle la supprime dès son 1er tour, SKILL.md §4.C et hook `rangement_fille.py`, et coupe les filles, constat b) : son id en « Conversations à supprimer » porte « ne pas toucher : filles à supprimer d'abord », et la mission dit « ne supprime pas l'ancienne maintenant, même si le hook de rangement le demande : ses filles d'abord (`mere-avec-filles.md` §3 et §4) ». Le rangement de la nouvelle (détachement, groupe, `[P]`) ne change pas.

## 2. La MÈRE : ménage de ses PROPRES agents et tâches de fond
§1.3 du SKILL.md appliqué à elle-même avant `start_session` ; résultat qui compte encore = noté au SUIVI (quoi, id de tâche, fichier de sortie).

## 3. La NOUVELLE `[P]` : recréer chaque fille SOUS ELLE
**L'app n'a AUCUN outil pour changer la mère d'une session** (ToolSearch du 20/12 : seulement `detach_session` et `move_sessions`). Recréer une fille est le seul moyen de la nicher sous la nouvelle. Ne jamais annoncer « rattachée » une fille seulement détachée.
- **Quand** : sur un message direct de l'utilisateur (téléphone compris) OU un pop-up `AskUserQuestion` répondu par lui (suffit, constaté le 20/12 sur le tour de mission). Tour lancé par une autre session (dont celui de mission : refus du classifieur) = aucun essai, pop-up « N filles en pause : je les recrée ? ». Refus en télécommande = réessayer à chacun de ses messages, aucune carte à attendre, le travail continue.
- **Comment** : flux de `fille-saturee.md` §2, une remplaçante par fille : aucun témoin `passation`, titre `[F] …`, `context: "fresh"`, worktree, modèle et effort de la liste, contrôle `get_session` dit. Mission : « tu es une fille `[F]`, remplaçante de <id de l'ancienne fille> : lis <son SUIVI>, attends son message d'état, réponds "reçu, repris" à ta mère, puis continue au Prochain pas exact ; ne te détache pas, ne supprime rien, rapports à ta mère ».
- **Transfert (fille→fille : NON encore testé en réel)** : remplaçante contrôlée, la nouvelle `[P]` donne son id à l'ANCIENNE fille (`SendMessage`) : « ta remplaçante est <id complet> : envoie-lui ton état par `SendMessage` (SUIVI, décisions, worktree, prochain pas, ce qui n'est pas écrit), puis arrête-toi sans rien supprimer ». La remplaçante répond « reçu, repris » à la nouvelle `[P]`. Pas de « reçu » = pas de suppression (§4.1) : le dire à l'utilisateur, sans boucle.
- Création encore refusée sur un message direct de l'utilisateur : hors télécommande, repli §6 pour cette fille ; en télécommande, pas de repli, réessayer à chacun de ses messages.

## 4. Ordre des suppressions
1. **Anciennes filles** : seulement après le « reçu, repris » de CHAQUE remplaçante, la nouvelle `[P]` envoie UN `SendMessage` à l'ancienne mère : « remplaçantes en place : supprime tes filles <ids complets> selon `fille-saturee.md` §3 et réponds la liste ». Chemin testé (§5 c). Refus (dont hook `garde_worktree.py`, `fille-saturee.md` §3.5) = pop-up à l'utilisateur, ids gardés, pas de boucle.
2. **Ancienne mère EN DERNIER, contrôle OBLIGATOIRE juste avant tout `delete_session` sur elle** : `list_sessions` ; si une session a encore pour `parentSessionId` l'ancienne mère, NE PAS supprimer : finir le point 1, ou repli §6, sinon pop-up à l'utilisateur.
3. Contrôle passé : la nouvelle `[P]` retire le « ne pas toucher », supprime l'ancienne mère (§4.C du SKILL.md, OK de l'utilisateur), puis vérifie AUSSITÔT que chaque remplaçante et chaque fille détachée est dans `list_sessions`, non archivée (`unarchive_session` sinon) et le dit.
4. Filles détachées (repli) : supprimées à leur fin par la nouvelle `[P]`, si l'app l'accepte.
5. Rapport : filles recréées / en pause / détachées (ids), anciennes filles et ancienne mère supprimées ou en attente de quoi.

## 5. État des constats (ne rien affirmer au-delà)
- **a) Détachement.** Fille héritée détachée par la nouvelle : impossible (20/12, `detach_session` ne vaut que pour soi ou une session lancée par soi), inutile avec la recréation. Qu'il protège une fille de la suppression de sa mère reste déduit, pas testé : d'où le contrôle du §4.2.
- **b) Suppression de la mère : constaté une fois le 19/12.** Elle a archivé et coupé une fille en plein travail ; `parentSessionId` resté sur la mère morte. Après suppression de ses filles (§4.3) : pas encore fait au 20/12 (attend l'OK de l'utilisateur), à compléter.
- **c) Suppression d'une fille héritée par l'ancienne mère : testé le 20/12 (suite 8 → 9), marche.** UN `SendMessage` (§4.1) → `delete_session` de l'ancienne fille, sans refus ; remplaçante non archivée. Suppression directe par la nouvelle `[P]` : pas essayée.
- **d) Recréation : testé le 20/12**, résultat au §3 « Quand » (refus = classifieur de l'auto mode, « Undermining Oversight ») ; rangement de la nouvelle `[P]` sans carte.
- **e) Transfert.** 20/12 : la 1re passation a supprimé l'ancienne fille SANS transfert (conversation perdue), d'où l'ordre du Principe ; message fille→fille et « reçu, repris » pas encore testés.
- Essai réel qui tranche : noté ici (date, résultat) et au registre.

## 6. Repli : détacher une fille (elle n'est alors PLUS accrochée)
Seulement si la fille est en plein travail et ne peut pas être arrêtée, OU si l'app refuse de créer sa remplaçante (§3, dernier point). Refus dû à l'origine du tour = pas un repli, on attend l'utilisateur.
1. Fille lancée par la mère : `detach_session(<id>)` par la mère (après la passation : demandé à l'ancienne mère par `SendMessage`). Fille non lancée par elle : `SendMessage` « détache-toi par `detach_session("self")` et réponds "détachée" ».
2. Contrôle `get_session` : `detached: true` ; le détachement vide le groupe : `move_sessions([<fille>], GROUPE)` aussitôt (GROUPE vide = sauter), contrôle `group`. Refus ou silence : un seul essai, « non détachée » au SUIVI ; le §4.2 bloque alors la suppression de la mère.
3. SUIVI, section « Filles héritées » (jamais « Conversations à supprimer » : un hook demanderait leur suppression) : id complet, worktree, tâche, état, détachée oui/non.
4. Poignée de main par la NOUVELLE `[P]`, une fois rangée : UN `SendMessage` par fille avec son id définitif (lu par `get_session("self")`) : « ta mère a fait sa passation ; ta principale est <id complet> ; rends ton rapport final par `SendMessage` EXPLICITE à cet id, chemins absolus ; ne supprime rien ». Réponse « reçu ». Plus de `parentSessionId` ni de note automatique : relire `list_events` si le rapport tarde.
5. Dire à l'utilisateur : « la fille <titre> n'est plus accrochée sous la principale (détachée, même groupe) ». Fille déjà `detached: true` (héritée) : elle le reste ; points 3 et 4 seulement.

## Ce qui ne change pas
- Une fille ne supprime jamais sa mère sans OK explicite de l'utilisateur ; une fille `[F]` de tâche confiée ne supprime rien.
- Une seule session écrit dans un worktree à la fois : l'ancienne fille est en pause avant que sa remplaçante commence.
- Suppression par id complet, jamais par titre ; au moindre doute, ne pas supprimer et le dire.
