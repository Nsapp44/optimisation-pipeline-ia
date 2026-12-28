# Règles de SUIVI.md (détail)

Réécrit en une seule version le 23/12/2026.

## Ce qu'il contient
- **État courant seulement**, 5 Ko visés, 8 maximum. Un SUIVI vivant par chantier, lu seulement par la conversation de ce chantier.
- Sections : état, **prochain pas exact**, **file des demandes** ouvertes (une ligne chacune, numéro gardé), décisions en vigueur, **ce qui n'a pas marché et pourquoi**, maquette / artefacts, questions, conversations, **méthodes de référence**. Section vide = « rien pour l'instant », on ne la supprime pas.

## Quand
- **Lu une fois** : au démarrage, après un résumé ou une grosse pause. Pas entre deux messages.
- **Réécrit (pas complété)** avant chaque compte rendu et à la fin de chaque étape, sans que l'utilisateur le demande.
- Note de passation lue = supprimée ; ses résultats durables vont dans `docs/`.

## Alléger sans rien perdre
1. Copier le SUIVI ENTIER, sans rien réécrire, dans `docs/chantiers/<chantier>/SUIVI_AAAA-MM-JJ_HHMM.md`, et ajouter une ligne à `INDEX.md` du même dossier (fichier, ce qu'on y retrouve).
2. Réécrire le vivant court. Garder les valeurs exactes et les listes ordonnées. (Test du 28/10 : compresser le texte ne fait rien gagner et perd des réponses.)
3. Contrôler : tout numéro de demande absent du nouveau doit être fini ; tout « validé » doit déjà être dans `DERNIERE_VERSION.md` (`rangeur` d'abord).
4. Toutes les archives sont gardées, jamais lues au démarrage : index ou `grep`.
5. Chantier fini ou en pause : même archivage, plus une fiche de reprise si utile.
6. Anciennes archives éparpillées : `git mv` dans ce dossier, une ligne d'index chacune.
7. Dépôt public ou de production : ni SUIVI ni archive.

## Méthodes de référence
- Une ligne par geste répété : « quoi → script (chemin), commande exacte, quand l'utiliser ». Écrite dès la 2e utilisation, jamais vidée à l'allègement.
- Avant d'écrire un script : `ls` du dossier d'outils et lecture de cette section.
- Le hook `memoire_methodes.py` demande au résumé de garder ces lignes.
- Code exact d'un gros fichier à recopier : par commande (`Copy-Item`).
