# Plusieurs chantiers : conversations, dossiers, fichiers partagés

**Quand la lire** : une conversation porte deux chantiers au moment de la passation, ou deux sessions travaillent sur le même site.

- **Un chantier = un worktree = une conversation active.** Le worktree est celui de l'app, persistant, noté au SUIVI. Deux sessions n'écrivent jamais dans le même dépôt sans worktree séparé.
- **Conversation qui porte deux chantiers** : une nouvelle conversation PAR chantier, chacune avec son titre `PROJET [tâche] détail`, son SUIVI et ses fichiers réservés. L'ancienne est ensuite supprimable.
- **Deux chantiers sur le même site** : l'un après l'autre par défaut ; le suivant démarre après le point du premier (SUIVI propre, passation faite). En parallèle seulement si l'utilisateur le demande :
  - fichiers réservés notés dans chaque SUIVI, commits limités à ses fichiers ;
  - `git status --short <fichier>` avant d'éditer un fichier partagé ; modifié et non commité par l'autre = ne pas y toucher, le noter, attendre ;
  - un seul écrivain par fichier partagé (SUIVI.md, maquette) ;
  - fusion par la DERNIÈRE session qui finit, seulement sur OK de l'utilisateur ; fichiers en commun = pop-up avant (skill `git-propre` §2) ;
  - push : `sauvegarde` seulement (skill `git-propre` §5).
- **Tâche hors sujet** : courte = la faire ou la donner à un agent ; petite question à part = fork `[F]` ; gros chantier différent = le proposer à l'utilisateur comme nouvelle conversation, jamais comme fork.
- Titres bien distincts : produit ou boutique dedans (`[P] ProduitA maquette …`, `[P] ProduitB boutique …`), jamais deux presque identiques.
- Deux conversations de deux chantiers ne se proposent jamais à la suppression l'une pour l'autre.
