# Vocabulaire : les bons termes (FR / EN)

Quand la lire : pour nommer un composant, un état ou un pattern sur la planche, dans un brief d'agent ou dans le rapport à l'utilisateur. Toujours le terme français, l'anglais entre parenthèses la première fois.

## Jetons de design (design tokens)
| Terme | Sens |
|---|---|
| Jeton primitif (primitive / global token) | valeur brute nommée : `--bleu-600: #266a86`, `--rayon-2: 4px` |
| Jeton sémantique (semantic / alias token) | rôle : `--fond-page`, `--texte`, `--accent-action`, `--bord-focus` ; pointe vers un primitif |
| Jeton de composant (component token) | `--bouton-primaire-fond`, `--bouton-hauteur-md` ; pointe vers un sémantique |
| Échelle (scale) | suite régulière : espacements 4/8/12/16/24/32, tailles de texte, rayons |
| Élévation (elevation) | niveau d'ombre ou de superposition |
Règle : un composant ne lit jamais un primitif directement (on change la marque en changeant les sémantiques).

## Anatomie d'un composant cliquable
Conteneur (container), libellé (label), icône de tête (leading icon), icône de queue (trailing icon), zone de clic (hit area / touch target, cible maison 44 × 44 px), anneau de focus (focus ring, `:focus-visible`), indicateur de chargement (spinner), badge de compteur (count badge).

## Boutons
| Terme | EN | Usage |
|---|---|---|
| Primaire | primary | l'action principale, une seule par zone |
| Secondaire | secondary | action utile mais moins forte |
| Tertiaire | tertiary | action discrète, souvent sans fond |
| Fantôme | ghost | contour ou rien, sur fond chargé |
| Destructive | destructive / danger | supprimer, vider, annuler une commande |
| Lien | link button | ressemble à un lien, agit comme un bouton |
| Bouton-icône | icon button | icône seule, nom accessible obligatoire |
| Groupe de boutons | button group | actions liées accolées |
| Bouton divisé | split button | action + menu de variantes |
| Bouton bascule | toggle button | sélectionné / non (`aria-pressed`) |
| Bouton d'action flottant | FAB | action unique flottante (appli mobile surtout) |
| Tailles | sm / md / lg | hauteur, marge interne, taille de texte |

## États (states)
Défaut (default/rest), survol (hover), focus visible (focus-visible), pressé/actif (pressed/active), désactivé (disabled), chargement (loading), succès (success), erreur (error), sélectionné (selected/toggled), visité (visited, liens seulement).

## Formulaires et retours
Champ texte (text field/input), zone de texte (textarea), liste déroulante (select), liste à saisie (combobox), case à cocher (checkbox), bouton radio, interrupteur (switch), texte d'aide (helper text), message d'erreur (inline error), étiquette flottante (floating label, à éviter par défaut).
Badge (badge : statut court, non cliquable), puce/chip (chip : filtre ou choix, cliquable, retirable), étiquette (tag), carte (card), toast/notification passagère (toast/snackbar), bandeau (banner), infobulle (tooltip), fenêtre modale (modal/dialog), état vide (empty state), squelette de chargement (skeleton).

## Navigation
| Terme | EN |
|---|---|
| En-tête collant | sticky header |
| Méga-menu | mega menu |
| Tiroir mobile / hors-champ | drawer / off-canvas |
| Menu hamburger | hamburger menu |
| Barre d'onglets du bas | bottom tab bar |
| Fil d'Ariane | breadcrumb |
| Onglets | tabs |
| Filtres / facettes | filters / faceted search |
| Tri | sort |
| Pagination / « charger plus » / défilement infini | pagination / load more / infinite scroll |
| Lien d'évitement | skip link |
| Pied de page | footer |

## E-commerce
Vignette produit (product card/tile), galerie produit, prix (prix barré = compare-at price, prix unitaire), ajout au panier (add to cart), mini-panier (mini cart / cart drawer), sélecteur de quantité (quantity stepper), sélecteur de variante (variant picker : taille, couleur en pastilles = swatches), badge promo/stock, barre de livraison offerte (free shipping bar), tunnel de commande (checkout), récapitulatif de commande.
