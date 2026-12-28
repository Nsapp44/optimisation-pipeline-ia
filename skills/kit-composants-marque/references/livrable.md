# Livrable : planche specimen, captures, rapport

Quand la lire : pour construire la planche HTML du kit, la capturer et rédiger le rapport final.

## Forme
- Une page HTML autonome (ou Artifact), sans dépendance réseau sauf polices ; rangée dans le dossier de propositions du projet (ex. `_propositions/kit-<marque>-vN.html`), citée dans `DERNIERE_VERSION.md` une fois validée.
- Jetons en variables CSS en tête (primitifs → sémantiques → composants).
- Plusieurs pistes (tours, `methode.md`) : **une seule planche**, une section par piste, même ordre interne ; en haut « ce qui est commun » et la recommandation. Aux tours 1-2, seulement ce que le tour demande ; les sections ci-dessous concernent la planche complète.
- Témoin « par défaut » à côté de chaque forme : `forme-bouton.md`.
- États forcés par classes (`.is-hover`, `.is-focus`, `.is-active`, `.is-loading`, `.is-success`, `.is-error`, `.is-selected`) en plus des vraies pseudo-classes, pour tout voir sans souris.
- Contenu réel du projet, jamais de faux texte.
- Chaque bloc : titre avec le **bon terme** (`vocabulaire.md`), ligne « Dérivé de : … », contrastes calculés affichés.

## Sections, dans cet ordre
1. **Traits de marque** : les 5-8 traits (une ligne chacun) et la règle de la piste en une phrase.
2. **Jetons** : couleurs (pastilles + rôles + ratios de contraste), typo (échelle, chiffres/prix), espacements, rayons/coupes, épaisseurs, ombres, mouvement (durées, courbe, version réduite).
3. **Boutons** : matrice variantes × états, une ligne par taille ; bouton-icône, bascule, groupe, divisé si utilisés ; avec/sans icône ; libellés réels (`boutons.md`).
4. **Champs** : texte, zone longue, liste, case, radio, interrupteur ; vide, rempli, focus, erreur + message, désactivé ; étiquette et aide. Même grammaire de forme que les boutons.
5. **Badges et puces** : statut, promo, stock ; puces de filtre (défaut, sélectionnée, retirable).
6. **Cartes, séparateurs, icônes** : 2-3 types de cartes selon le rôle (produit, mise en avant, info ; coins, bord, fond, ombre ou non) ; prix, ajout panier, sélecteur de quantité si e-commerce. Séparateurs : de section, fin de liste, intercalaire de marque (épaisseur, rythme, mobile). Icônes : une famille (graisse, coins, grille, taille), 8-10 icônes réelles du projet, silhouette complète.
7. **Retours** : toast, bandeau, état vide, squelette.
8. **Navigation PC** : en-tête collant, méga-menu ouvert, fil d'Ariane, onglets, filtres + tri, pagination (`navigation.md`).
9. **Navigation téléphone** : en-tête compact, tiroir ouvert, barre du bas si appli, panneau de filtres.
10. **Pied de page** : PC et téléphone (accordéons).
11. **En contexte réel** : un morceau d'écran vrai (fiche produit ou liste) composé uniquement avec le kit.

## Captures (skill `verif-ecran`)
- Pleine page à 1440, 768 et 375 px ; thème sombre de Windows : fond et texte fixés partout.
- Zooms (×2) sur : matrice des boutons, anneau de focus, chargement, tiroir ouvert, pointillés SVG aux coins.
- Regarder chaque capture soi-même avant de la rendre ; jamais d'aperçu non regardé.
- **Geste filmé** (règle dure ; bandes d'images) : `construction-finition.md` § g ; résultat au point 9 du rapport.

## Rapport final (à rendre tel quel)
1. Chemin de la planche + version ; skills utilisés.
2. Traits retenus et, par piste : règle, référence réelle, risque, recommandation.
3. Contrastes : tableau paire / ratio / usage permis (calculés par script).
4. Recette boutons (`boutons.md` §5) et navigation (`navigation.md`) : cases cochées, celles qui ne le sont pas expliquées.
5. Relectures faites : `design-critique` et `accessibility-review` (planche finale), `anti-ia.md`.
6. Captures regardées (lesquelles, quelles largeurs).
7. **Liste d'écarts** : avec le kit d'identité, avec ce que l'utilisateur a validé, composants génériques restants. Liste vide = écrire « aucun écart ».
8. Question pour le pop-up du fil principal (2-4 options, recommandation en premier).
9. Geste filmé : par forme, la phrase « ce que dit le clic », les deux bandes (souris 1440, toucher 375), l'image où la phrase se voit, la mesure du filet.

## Test de la planche, puis après validation
Composant nouveau ou modifié, test logo masqué : `~/.claude/skills/identite-marque/references/kit-identite.md`.
