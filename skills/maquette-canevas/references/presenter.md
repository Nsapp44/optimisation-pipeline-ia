# Présenter la maquette, retours, ménage

Quand la lire : pour montrer une version à l'utilisateur, traiter ses retours, ou ranger après validation.

## 5. Présenter à l'utilisateur
- **Questions numérotées** Q1, Q2… dans la note orange : un choix net, options et ma recommandation ; ce qui est décidé n'y figure plus.
- **Écarts maquette / plan** (écran ajouté, champ retiré) écrits dans `SUIVI.md` / la SPEC, sinon le code suivra l'ancien plan.
- L'appli finale reste claire (thème sombre : contrôle 5 de `verifier-publier.md`).
- Deux lignes : lien du canevas, version, planches modifiées, questions en attente.
- **Tour de retours** : 1) noter ses réponses dans `SUIVI.md` / SPEC / CLAUDE.md du projet ; 2) modifier les sources, reconstruire, refaire les contrôles 1-5 de `verifier-publier.md`, parcours cliqué compris ; 3) publier une **nouvelle version** du même canevas ; 4) la note orange ne garde que les questions ouvertes (dernière note « maquette vX validée » quand tout est répondu) ; 5) deux lignes : lien, version, changements. Un exemple dessiné n'est qu'un exemple : ne pas le figer dans la SPEC sans le dire.
- Modifier les sources par Edit, ou par un script Python écrit avec Write (un heredoc bash transforme `\\n` en vrai retour à la ligne ; le Python Windows ne lit pas `/c/...`).
- **Ménage après validation** : 1) anciennes versions dans `maquette\_archive\<date>\` (jamais supprimer) ; 2) ne laisser que la référence et ce qui est en cours ; 3) retirer les liens morts ; 4) en tête de `SUIVI.md`, bloc « MAQUETTE QUI FAIT FOI » (fichier ou lien du canevas + version, ce qui est archivé, ce qui reste) ; 5) doute sur la référence : capture à l'utilisateur avant de dessiner.
- **Point maquette** (Opus medium, vraie appli lancée, captures, comparaison, maquette mise à jour) à proposer à la fin d'un jalon touchant 3 écrans ou plus.
