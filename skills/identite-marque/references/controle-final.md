# Contrôle final : chaque composant pointe vers le kit

Quand la lire : avant de coder un écran d'après le kit, et avant de dire « fini » sur un écran ou une maquette.

## Avant de coder
- Trouver le kit validé du projet : ligne de `DERNIERE_VERSION.md` (la citer) ou section de `SUIVI.md`. Ne jamais inventer un kit.
- Petite retouche d'un produit en ligne qui a une charte validée mais pas de kit : la charte fait foi, on code d'après elle ; le rapport le dit en tête et liste les composants génériques repérés (tableau ci-dessous).
- Sinon, pas de kit validé, même avec une maquette validée : ne pas coder l'écran ; s'arrêter et rendre « pas de kit d'identité validé pour <projet> ».
- Lister les composants dont l'écran a besoin et vérifier que chacun existe dans le kit. Composant absent : le signaler avant de coder (ajout au kit à faire valider), pas de substitut « standard ».

## Le contrôle
Pour chaque écran, un tableau :

| Composant de l'écran | Élément du kit (nom) | Conforme ? | Écart |
|---|---|---|---|
| bouton « Demander un devis » | bouton principal | oui | aucun |
| carte témoignage | (aucun) | NON | cadre par défaut, à dériver du kit |

Passer en revue, sans rien oublier : boutons et tous leurs états, champs, cadres, séparateurs, icônes, titres/texte/chiffres, motifs, composition des blocs, survols et animations, états vides et messages d'erreur, pied et en-tête.

## Règles
- Une ligne « (aucun) » = un **défaut à signaler**, même si le rendu paraît correct. On ne le masque pas, on ne le range pas en « détail ».
- Un écart volontaire avec le kit est une décision de l'utilisateur, pas de l'agent.
- Vérifier sur capture réelle, pas sur le code (largeurs, thème sombre, méthode : skill `verif-ecran`).
- Couleurs (web) : avant « fini », lancer sur les sources `couleurs_hors_variables.py` (commande : skill `verif-ecran`). « Déjà en variable » = à remplacer par la variable ; « hors palette » = ajoutée au kit, retirée, ou justifiée dans le rapport (dégradé, ombre, matière). Une maquette déjà validée ne change pas d'apparence : on crée la variable à la même valeur.
- Site de plusieurs pages : contrôle page contre page, voir `kit-identite.md` « Règles communes à tout le site ».
- Relire la capture avec `signaux-ia.md` : un composant peut pointer vers le kit et rester générique s'il est mal appliqué.

## Rapport de fin (à rendre tel quel)
1. Kit utilisé : chemin + version (ligne citée).
2. Tableau de contrôle par écran.
3. Défauts : composants non dérivés du kit, écarts, composants manquants au kit (avec proposition).
4. Captures regardées (lesquelles, quelles largeurs).
5. Verdict en une phrase : « logo masqué, on reconnaît / on ne reconnaît pas la marque, parce que … ».

Liste de défauts vide = l'écrire (« aucun défaut »), ne pas omettre la section.
