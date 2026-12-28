# Méthode : de la piste choisie au kit validé

Quand la lire : une piste est choisie (skill `ideation`, à faire d'abord) et il faut en tirer l'identité, ou quand l'utilisateur dit qu'un rendu manque d'identité.

## 1. Repérer ce qui est déjà identitaire
- Lire `SUIVI.md`, `DERNIERE_VERSION.md` et la maquette en cours ; relever ce que l'utilisateur a validé ou félicité (ses mots), et ce qu'il a rejeté.
- Dresser deux listes courtes : « à garder tel quel » et « vocabulaire à décliner » (une forme, un rythme, un geste d'animation, une manière de couper l'image).
- Ce vocabulaire est la matière première du kit : un bouton, une rainure ou un cadre doit en reprendre quelque chose. On ne repart jamais d'une page blanche si le projet a déjà une signature.
- Projet sans rien de validé : la signature se cherche dans le métier et l'histoire de l'entreprise (outils, matières, gestes, lieu, logo existant), pas dans la mode du moment.

## 2. Reformuler
Une ligne : « <marque> doit se reconnaître à … ». Si on ne sait pas finir la phrase, l'idée n'est pas encore trouvée : revenir à `ideation`, ne pas dessiner le kit.

## 3. État des lieux (`chercheur-web`, jamais de mémoire)
Demander, en parallèle du repérage :
- polices : fondeurs et catalogues **libres à usage commercial**, licence citée pour chaque police (nom de la licence + lien) ; licence absente ou douteuse = écartée ;
- références : studios et marques **réels** du même métier ou à forte identité (lien, ce qu'on y observe : forme des boutons, séparateurs, grille, typo) ;
- rendu attendu : tableau « trouvé / licence / utile / pourquoi / on prend ».
Aucune référence inventée ; une piste sans référence réelle n'est pas présentable.

## 4. Variantes d'identité dans la piste choisie (Opus)
Seulement si polices, formes ou composition restent ouvertes ; déjà fixées par la maquette choisie : passer à l'étape 6.
- 2-3 pistes **vraiment différentes** (pas trois réglages d'une même idée), côte à côte dans un Artifact de propositions.
- Boutons et composants : `kit-composants-marque`.
- Chaque piste montre, sur un vrai morceau du projet (pas un faux texte) : couple de polices, bouton principal et secondaire, un cadre, un séparateur, l'agencement d'un bloc titre + texte.
- Chaque piste porte : son nom, sa référence réelle, ce qu'elle reprend de la signature existante, son risque.
- Relire chaque piste avec `signaux-ia.md` avant de la montrer ; ne jamais envoyer un aperçu non regardé.

## 5. Choix
- Le fil principal envoie les planches + un pop-up `AskUserQuestion` (recommandation en premier). Un agent rend planches et recommandation, il ne questionne pas.
- Rien n'est codé dans le site ou l'appli avant ce choix.

## 6. Kit
La piste retenue devient la planche complète : voir `kit-identite.md`. Validation de l'utilisateur sur la planche, puis seulement le code, même pour une seule page.

## Pièges
- Proposer un kit « propre » mais interchangeable (test de la planche : `kit-identite.md`).
- Refaire ce qui était déjà validé (en-tête, pied, héros) sous prétexte de cohérence : c'est le kit qui s'aligne sur eux.
- Sauter le kit parce que le brief est détaillé : un brief ne remplace ni la planche ni la validation.
