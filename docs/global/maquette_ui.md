# maquette_ui.md — Méthode de capture et format du rapport

Les règles de maquette (maquette d'abord, Opus medium, « le code doit ressembler à la maquette ») et du thème sombre de Windows sont dans `CLAUDE.md` : **voir CLAUDE.md** (source de vérité). Ce doc ne garde que ce qui lui est propre.

- **Points maquette réguliers** : après un lot de gros changements front + back, ou quand la dernière passe date, **me proposer une session Opus medium « point maquette »** : lancer la vraie appli, naviguer, prendre des captures, vérifier logique et lisibilité, comparer à la maquette et la mettre à jour. Dosage : fin d'un jalon qui touche 3 écrans ou plus, ou ajoute un écran ; pas pour une petite correction. L'écrire comme étape dans le plan / SUIVI.md d'un chantier d'interface.
- **Avant « fini » sur un écran**, la conversation qui code le lance et le regarde en vrai (Qt : `widget.grab().save("x.png")`, même en `offscreen` ; web : navigateur) : lisibilité, alignements, textes coupés, états vides et d'erreur. Plus de 2-3 captures → dans un agent. Méthode Qt (captures état par état, contrôle sombre au pixel, mesures par introspection) : skill `verif-ecran` (fichier `qt.md`).
- **Format du rapport** : captures avant/après côte à côte, liste des changements (une ligne chacun), verdict d'`architecte` (2-3 lignes), écarts restants (même liste vide). Sans cela, pas « fait ».
