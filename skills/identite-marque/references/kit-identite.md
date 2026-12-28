# Le kit d'identité : contenu de la planche

Quand la lire : pour construire, compléter ou relire la planche du kit (après le choix d'une piste, avant de coder).
Le kit se tire de la maquette choisie. Marque qui a déjà un site : il décrit d'abord ce qui est gardé, à l'identique. Boutons et composants (forme, états, recette) : `kit-composants-marque`.

## Forme
- Une seule planche : page HTML autonome ou Artifact, rangée dans le projet (dossier de maquettes), citée dans `DERNIERE_VERSION.md` une fois validée.
- Chaque élément a un **nom** (ex. « bouton principal », « séparateur A ») : c'est ce nom que les écrans citeront au contrôle final.
- Chaque élément montre d'où il vient : une ligne « dérivé de … » (élément de signature du projet ou référence réelle).
- Largeurs et thème sombre à vérifier : skill `verif-ecran`.

## Ce que la planche contient (exigé : seulement ce que le site utilise vraiment ; un élément absent est noté « pas utilisé », jamais inventé)
| Élément | À montrer |
|---|---|
| Boutons | principal, secondaire, discret/lien ; états repos, survol, focus clavier, enfoncé, désactivé ; avec et sans icône ; tailles utilisées |
| Champs de formulaire | texte, zone longue, liste, case/bascule ; états vide, rempli, focus, erreur (avec message), désactivé ; étiquette et aide |
| Cadres / cartes | 2-3 types distincts selon le rôle (contenu, mise en avant, donnée) : coins, bord, fond, ombre ou non ; pas un seul cadre répété |
| Rainures et séparateurs | séparateur de section, séparateur fin dans une liste, intercalaire décoratif ; épaisseur, rythme, comportement sur mobile |
| Icônes | une famille unique : graisse du trait, coins, grille, taille ; 8-10 icônes réelles du projet, pas un jeu générique non retouché |
| Typographie | titres, texte courant, chiffres (prix, mesures, tableaux) ; échelle des tailles, interlignage, graisses ; le couple de polices avec sa justification et sa licence |
| Motifs récurrents | la ou les formes signature et où elles reviennent (fonds, puces, transitions, survols, coupes d'image) ; règle de dosage |
| Règle de composition | grille, marges, alignements, largeur de colonne de texte, façon de placer titre/texte/image, alternance des blocs ; un exemple de bloc composé |
| Couleurs | rôles (fond, texte, accent, alerte), contrastes vérifiés (texte lisible sur chaque fond) |
| Mouvement | voir « Règles communes à tout le site » ci-dessous |

Les lignes Couleurs et Mouvement sont un ajout à la liste de l'utilisateur (à valider par lui).

## Règles communes à tout le site
- **Une seule façon de bouger** : durées, courbes, un geste signature et sa version réduite, relevés dans la maquette choisie, en variables communes ; aucune page n'invente les siennes.
- **Page contre page** : avant « fini », en-tête, pied, boutons, titres et transitions de chaque page comparés à ceux des autres pages, captures côte à côte ; tout écart est listé.

## Typographie : justification exigée
- Dire pourquoi CE couple pour CETTE marque (métier, ton, histoire), pas « lisible et moderne ».
- Inter, Roboto, Space Grotesk, Poppins et autres choix réflexes ne sont pas interdits, mais jamais pris par défaut : s'ils restent, la planche dit pourquoi et ce qui les rend propres à la marque (réglages, chiffres, association).
- Chiffres traités à part (alignés en tableau, style des prix) : c'est un marqueur d'identité souvent oublié.
- Licence commerciale citée (source : `chercheur-web`).

## Test de la planche avant de la montrer
1. Masquer le logo et le nom : reconnaît-on encore la marque ? Irait-il aussi bien à une autre entreprise ? Alors le kit est générique : repartir d'un trait de la marque.
2. Chaque élément a-t-il sa ligne « dérivé de … » ? Un élément sans origine est un défaut.
3. Les éléments se répondent-ils (même angle, même épaisseur, même rythme) ? Une famille, pas une collection.
4. Relecture avec `signaux-ia.md`.

## Après validation
- Les écrans ne s'écrivent qu'à partir du kit. Un besoin nouveau (composant absent) = on l'ajoute d'abord à la planche, l'utilisateur le voit, puis on l'utilise.
- Modifier un élément validé = décision de l'utilisateur, jamais un ajustement silencieux dans un écran.
