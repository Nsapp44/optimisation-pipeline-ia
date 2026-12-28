# Méthode : des traits de marque à la planche choisie

Quand la lire : au démarrage d'un kit de composants, à une refonte des composants, ou quand l'utilisateur trouve des composants « génériques ». Le repérage de l'identité et l'état des lieux suivent `identite-marque` (`references/methode.md`) : ne pas les refaire ici, en reprendre le résultat.

## a. Explorer et tirer 5-8 traits
- Lire : moodboard du projet, kit d'identité s'il existe, `DERNIERE_VERSION.md` (citer la ligne), `SUIVI.md`, logo, emballage, photos produit.
- Un trait = quelque chose qu'on peut **dessiner** : une matière (kraft, tôle, lin), un geste (plier, coudre, graver), un objet signature (ticket, étiquette, poinçon), un ton (sec, chaleureux, technique), une manière de couper (angle, encoche, perforation).
- Écrire chaque trait en une ligne : « trait → où il peut vivre dans un composant » (ex. « perforation du ticket → bord du bouton secondaire, séparateur »).
- Pas de trait abstrait (« moderne », « premium ») : il ne produit aucune forme.

## b. Dériver les jetons (3 couches : primitif → sémantique → composant)
- **Couleur** : primitifs de la marque, puis rôles (fond, surface, texte, texte atténué, accent action, survol, bord, focus, succès, erreur). Chaque paire texte/fond **calculée** par script (formule de luminance WCAG) et notée sur la planche : 4,5:1 texte normal, 3:1 grand texte (≥ 24 px, ou ≥ 18,66 px gras) et composants non textuels (bord de champ, anneau de focus).
- **Typo** : rôle de chaque police (titres, texte, chiffres/prix), échelle, graisses ; choix et licence via `chercheur-web`.
- **Rayons, épaisseurs de trait, ombres** : tirés d'un trait (ex. coin coupé plutôt que rayon ; ombre portée nette d'un objet posé plutôt que flou).
- **Mouvement** : ceux du site (`identite-marque`, `kit-identite.md` « Règles communes à tout le site ») ; chiffres de départ : `construction-finition.md` § b.
- **Espacements** : échelle sur 4 ou 8 px.

## Dégrossissage en tours : seulement si l'utilisateur hésite sur une forme
Demandé par l'utilisateur le 05/12/2026, limité à ce cas le 23/12/2026. Forme claire dans la maquette choisie : passer directement à la planche (étape d).
- **Tour 1, pré-formes floues** : 4-6 pistes vraiment différentes en basse fidélité (silhouettes, matières, gestes ; ni états ni détails). L'utilisateur choisit.
- **Tour 2, formes** : par défaut 3-4 propositions dans la piste choisie, chacune FINIE (geste qui marche, filmé, sans filet : `construction-finition.md` § g). Si l'utilisateur demande un autre nombre ou des essais grossiers, sa demande prime. L'utilisateur choisit.
- **Tour 3, tous les états** : la planche complète (étape d).
- Toutes les pistes d'un tour vont dans **UN seul Artifact ou une seule planche**, côte à côte ; jamais un agent par piste.

## c. Pistes vraiment différentes (tours 1 et 2)
- Chaque piste part d'un trait différent et a : un nom, sa règle en une phrase (ex. « ce qu'on achète porte un ticket ; ce sur quoi on clique est cousu »), sa référence réelle, son risque, pour qui/où elle marche.
- Tour 1 : silhouette du bouton primaire et du secondaire, une matière, un geste, en basse fidélité ; aucun état.
- Tour 2 : formes précises du primaire, du secondaire, d'un champ, d'une carte, d'un badge et de l'en-tête ; état de repos seulement, plus le geste signature du bouton (survol, appui, relâché), construit et filmé.
- Relire chaque piste avec `anti-ia.md` et le témoin « par défaut » (`forme-bouton.md`) avant de la montrer.

## d. Planche specimen complète
Pour la forme retenue : format et ordre dans `livrable.md`, boutons selon `boutons.md`, navigation selon `navigation.md`.

## e. Relectures
Une fois, sur la planche finale : `design-critique` (hiérarchie, cohérence) puis `accessibility-review` (contrastes, clavier, cibles) ; corriger, puis captures réelles regardées.

## f. Choix
L'agent rend planches + recommandation argumentée ; le fil principal envoie un pop-up `AskUserQuestion` (recommandation en premier, 2-4 options). Rien n'est codé dans les écrans avant le choix.

## Cas « marque déjà validée »
- Lister ce que l'utilisateur a validé ou aimé (ses mots, date) : on le garde à l'identique.
- Les pistes ne portent que sur ce qui manque ou a été rejeté ; elles doivent s'accorder avec l'existant (même angle, même épaisseur, même palette).
- Un écart avec l'existant validé = question à l'utilisateur, jamais un ajustement silencieux.
