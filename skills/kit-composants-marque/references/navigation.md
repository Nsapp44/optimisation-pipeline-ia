# Navigation : PC, tablette, téléphone

Quand la lire : pour concevoir, coder ou relire en-tête, menu, tiroir, onglets, fil d'Ariane, filtres, tri, pagination ou pied de page.

## Patterns par largeur
| Élément | PC (≥ 1024) | Tablette (768) | Téléphone (375) |
|---|---|---|---|
| En-tête | collant, logo + menu + recherche + compte + panier | collant, menu réduit ou tiroir | collant compact (≤ 64 px), logo + panier + bouton menu |
| Catalogue profond | méga-menu (colonnes, une image au plus) | tiroir | tiroir hors-champ par niveaux, retour en haut du tiroir |
| Actions fréquentes (appli) | barre latérale | barre latérale repliée | barre d'onglets du bas (3-5 entrées, icône + libellé) |
| Filtres | colonne latérale de facettes | tiroir de filtres | bouton « Filtres (n) » qui ouvre un panneau plein écran, « Voir n résultats » collant en bas |
| Tri | liste déroulante au-dessus de la grille | idem | dans le panneau ou feuille du bas |
| Liste longue | pagination numérotée (référencement, retour possible) | idem | « charger plus » (garde la position) ; défilement infini à éviter s'il y a un pied de page |
| Fil d'Ariane | complet | complet | dernier niveau parent seulement (« ← Mugs ») |

## États actifs
- Page courante : `aria-current="page"` + marque visible autre que la couleur seule (trait, fond, graisse).
- Onglet actif : `role="tab"`, `aria-selected="true"`, indicateur dérivé du kit.
- Filtre appliqué : puce retirable (« Bleu × ») au-dessus des résultats + compteur ; « Tout effacer ».
- Survol des entrées sous `(hover:hover)` seulement ; méga-menu ouvert au clic ou survol avec délai (≈ 150 ms) et jamais au seul survol au toucher.

## Clavier et lecteur d'écran
- Lien d'évitement « Aller au contenu » premier élément focusable.
- Bouton de menu/tiroir : `<button aria-expanded="false" aria-controls="id">` ; libellé accessible (« Menu »).
- Tiroir ouvert : focus déplacé dedans, **piège de focus** (Tab tourne dans le tiroir), Échap ferme, focus rendu au bouton d'ouverture ; fond inerte (`inert`) et non défilable.
- Méga-menu : ouvrable à Entrée/Espace, Échap ferme, flèches facultatives ; pas de `role="menu"` pour une navigation de site (liste de liens simple).
- Onglets : flèches gauche/droite entre onglets, Tab vers le panneau.
- Pagination : `<nav aria-label="Pagination">`, page courante `aria-current`, flèches avec libellé (« Page suivante »).
- Zones de clic ≥ 44 px, même pour les entrées de pied de page et le fil d'Ariane sur téléphone.

## Pied de page
- Colonnes de liens groupés (boutique, aide, atelier, légal), coordonnées, réseaux, inscription lettre d'info (champ + bouton du kit), moyens de paiement.
- Téléphone : colonnes en accordéons (`<details>` ou bouton `aria-expanded`), légal toujours visible.
- C'est un endroit où la marque peut s'exprimer (matière, motif) : ne pas le laisser générique.

## Signature de marque
- Indicateur d'actif, séparateurs et fond du tiroir tirés d'un trait du kit (ex. onglet actif en ticket, séparateur perforé).
- En-tête collant : il peut se compacter au défilement (transform, pas de changement de hauteur animé qui fait sauter la page).

## Checklist navigation
- [ ] Les 3 largeurs montrées sur la planche (PC, tablette, téléphone), tiroir ouvert inclus.
- [ ] Page/onglet/filtre actif visibles sans la couleur seule.
- [ ] `aria-current`, `aria-expanded`, piège de focus et Échap vérifiés au clavier.
- [ ] Lien d'évitement présent.
- [ ] Compteur panier annoncé (texte masqué « 2 articles »).
- [ ] Contrastes calculés pour chaque état.
- [ ] Aucun composant de navigation hors kit (relire `anti-ia.md`).
