# Boutons : variantes, tailles, états, recette

Quand la lire : pour concevoir, coder ou relire n'importe quel bouton (y compris bouton-icône, bascule, lien-bouton). C'est le cœur du kit : un bouton générique suffit à faire « IA ».

## 0. Forme
Silhouette, coupe, pièce qui bouge, témoin « par défaut », signature : lire `forme-bouton.md` (règles dures, avant tout état).

## 0 bis. Typologie des gestes (règle l'utilisateur 06/12 : bien différencier choisir, agir…)
Chaque contrôle annonce son GESTE par sa forme, avant même qu'on lise le libellé. Ne jamais mélanger deux gestes dans une même forme.
| Geste | Exemples | Forme | Couleur |
|---|---|---|---|
| **Choisir** (une option parmi plusieurs, réversible, rien n'est envoyé) | durée 30 j, Pourcentage/Montant, qualité, matériau, filtre | case carrée cochée/vide (groupe segmenté, cartes à case, liste) | couleur de SÉLECTION, jamais celle d'action |
| **Cocher** (activer/désactiver une option) | accepter les CGV, multicolore oui/non | case à cocher ou interrupteur | sélection |
| **Agir / valider** (envoie, crée, ajoute ; action principale de l'écran) | Créer le code, Envoyer pour expertise, Ajouter au panier, Payer | bouton plein + pastille + FLÈCHE | couleur d'ACTION ; UN seul principal par zone |
| **Avancer / naviguer** (étape suivante, voir plus, aller ailleurs) | Étape suivante, Voir les réalisations | bouton fléché secondaire ou lien fléché | contour / texte |
| **Action secondaire** (annuler, retour, modifier) | Annuler, Modifier | bouton contour ou texte, sans flèche | neutre |
| **Destructive** (supprimer, désactiver) | Supprimer le code | texte/contour rouge-brique + CONFIRMATION | danger, jamais la couleur d'action |
| **Icône seule** (outil récurrent d'en-tête) | panier, compte, réglages | silhouette nue, libellé accessible | encre |
Méthode : sur chaque écran, inventorier les contrôles et les classer dans ce tableau AVANT de coder ; un contrôle qui hésite entre deux lignes = le signaler.
**Au moment de concevoir un site** : proposer à l'utilisateur (pop-up ou planche) s'il faut d'autres types (ex. bouton « tertiaire », menu d'actions « ⋯ », bouton bascule, étapes numérotées) ; la décision se prend site par site, jamais d'office.

## 1. La matrice à montrer
Lignes = variantes (primaire, secondaire, tertiaire, fantôme, destructive, lien ; + bouton-icône, bascule). Colonnes = états. Une ligne par taille utilisée (sm 36, md 44, lg 52 px de haut à titre indicatif ; la zone de clic reste ≥ 44 px même si le dessin est plus petit, par marge ou pseudo-élément).
Sur la planche, chaque état est **forcé statiquement** par une classe (`:is(:hover,.is-hover)`, `.is-focus`, `.is-active`, `.is-loading`…) pour être visible sans souris et capturable.

| État | Ce qui change | Piège |
|---|---|---|
| Défaut | fond, bord, libellé selon la variante | primaire et secondaire trop proches |
| Survol | couleur (fond ou bord) et/ou geste signature | seulement si `@media (hover:hover)` : sinon survol collant au toucher |
| Focus visible | anneau net, contraste ≥ 3:1 contre les deux fonds (double anneau fond + encre) | `outline: none` sans remplacement ; focus montré au clic souris (utiliser `:focus-visible`) |
| Pressé | enfoncement (translateY 1 px, ombre réduite) ou teinte plus sombre | délai : doit répondre < 100 ms |
| Désactivé | contraste réduit mais libellé lisible ; `cursor: not-allowed` | préférer `aria-disabled="true"` + explication à côté, si l'utilisateur doit comprendre pourquoi |
| Chargement | spinner à la place de l'icône ou par-dessus le libellé masqué (`visibility:hidden`) : **largeur inchangée** ; `aria-busy="true"`, double clic bloqué | texte « Chargement… » qui change la largeur |
| Succès | coche + libellé court (« Ajouté »), 1,5-2 s, puis retour ; annoncé (`aria-live="polite"`) | couleur seule sans icône ni texte |
| Erreur | bord/fond d'alerte + message près du bouton, l'action reste possible | bouton rouge sans explication |
| Sélectionné (bascule) | état plein vs vide, `aria-pressed` ; différent du survol | se confond avec le focus |

## 2. Libellés (avec `ux-copy`)
- Verbe d'action + objet : « Personnaliser le mug », « Ajouter au panier », « Supprimer l'adresse ». Jamais « OK », « Valider », « Voir », « Envoyer » seul.
- Même action = même mot partout. Libellé destructif = conséquence nommée (« Vider le panier »).
- Majuscule en début seulement ; pas de capitales forcées sauf si le kit le décide (lisibilité).
- Largeur mini (ex. 96 px md) pour qu'un libellé court ne fasse pas un bouton chétif ; libellé long : retour à la ligne interdit, prévoir la version courte.

## 3. Icônes
- Icône de tête = nature de l'action (panier, crayon) ; icône de queue = flèche pour agir ou passer une étape (§ 0 bis), chevron pour ouvrir un menu ; pas de flèche sur une action secondaire. Une seule des deux en général.
- Famille du kit (même trait, mêmes coins), taille liée à la taille de texte, alignée sur la ligne de texte.
- Bouton-icône : `aria-label` obligatoire, infobulle si le sens n'est pas évident, zone 44 px ; il peut être nu (silhouette seule, sans cadre) : voir l'exception de `forme-bouton.md`.
- Jamais d'emoji en guise d'icône.

## 4. Mouvement
- Déplacements et effets par `transform` et `opacity` uniquement (jamais `width`, `height`, `top`, `margin`, `padding` animés). Changements de couleur par propriétés nommées : `transition: background-color .15s, border-color .15s, color .15s, transform .12s`. Jamais `transition: all`.
- Un seul geste signature par variante (ex. le ticket qui pivote de 2°), réservé au primaire ou à un seul bouton par page s'il est fort.
- `@media (prefers-reduced-motion: reduce)` : plus de déplacement, la couleur suffit.

## 5. Recette d'un bouton (cocher avant « fait »)
- [ ] Forme de base tirée du logo (pas de pilule ni de chevron standard non issus du logo) ; histoire d'une ligne écrite.
- [ ] Une seule coupe, même place, angles constants ; chaque ornement bouge ou change à un état ; aucun signe de plan technique, aucune icône en fragments.
- [ ] Témoin « par défaut » à côté : la différence se voit au premier coup d'œil.
- [ ] Toutes les variantes × tailles × 9 états présentes sur la planche, état forcé visible.
- [ ] Contrastes calculés : libellé ≥ 4,5:1 (ou grand texte ≥ 3:1), bord/anneau ≥ 3:1.
- [ ] Zone de clic ≥ 44 px ; espacement ≥ 8 px entre deux boutons.
- [ ] Clavier : Tab atteint, Entrée/Espace déclenche, focus visible, ordre logique.
- [ ] Chargement sans saut de largeur ; double clic bloqué ; succès/erreur annoncés.
- [ ] Survol sous `(hover:hover)` ; rien de collant au toucher.
- [ ] Pas de `transition: all` ; mouvement en transform/opacity ; reduced-motion traité.
- [ ] Libellé = verbe + objet, relu avec `ux-copy`.
- [ ] Ligne « Dérivé de : … » ; relu avec `anti-ia.md`.
- [ ] Écran vérifié avec `verif-ecran` (largeurs, thème sombre).
