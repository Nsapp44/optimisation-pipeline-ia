# Anti-« fait par IA » : compléments pour les composants

Quand la lire : avant de montrer une piste ou une planche, en relecture, ou quand l'utilisateur dit « générique », « ça fait IA ». Lire d'abord la liste de base de `identite-marque` (`~/.claude/skills/identite-marque/references/signaux-ia.md` : pilules identiques, rainures grises, cadres tous pareils, typos réflexes, icônes standard, ombres et survols identiques, étiquettes en capitales, trois cartes). Ici : les compléments propres aux composants.

## Principe
Dé-IA-tiser = partir d'un objet ou d'une matière réelle de la marque (ticket, étiquette, emballage, outil, geste d'atelier), pas d'un effet à la mode. On remplace un détail générique par un détail **de la marque**, jamais par une décoration de plus.

## Signes à bannir et quoi faire à la place
| Signe | Faire à la place |
|---|---|
| Dégradé violet-bleu, halo lumineux | couleurs de la marque en aplat ; texture ou matière réelle si besoin de relief |
| Emoji en guise d'icône | famille d'icônes du kit (même trait, mêmes coins) |
| Rayon 8 px partout + ombre douce floue | rayon, coupe ou encoche tirés d'un trait ; ombre nette d'un objet posé, ou à plat |
| `border: dashed` / `outline: dashed` pour un pointillé | pointillé ou perforation en SVG : `pathLength` fixé + `stroke-dasharray` calculé pour que les tirets tombent juste aux coins ; ou rangée de trous (masque/`radial-gradient`) |
| Verre dépoli (glassmorphism) sans raison | surface opaque de la marque ; flou seulement sur une photo dessous, si c'est voulu |
| Bouton pilule, chevron standard, signes décoratifs épars (coupes, fils, cotes) | `forme-bouton.md` |
| Flèche « → » partout | flèche seulement pour agir ou avancer (`boutons.md` § 0 bis) |
| Faux texte (lorem, « Produit 1 ») | vrais produits, vrais prix, vrais libellés du projet |
| Couleur d'accent mise partout | accent réservé à l'action principale ; le reste en neutres de la marque |

## Pointillé SVG propre (rappel technique)
- Le tracé reçoit `pathLength="100"` (ou le périmètre réel) ; `stroke-dasharray` = longueur totale / nombre de tirets, réparti en trait + espace, pour un nombre entier de motifs.
- `vector-effect: non-scaling-stroke` si le SVG est étiré ; `preserveAspectRatio="none"` pour suivre le bouton.
- Coins : commencer le tracé au milieu d'un côté pour éviter un tiret coupé dans un coin.

## Avant de montrer
Test de la planche : `~/.claude/skills/identite-marque/references/kit-identite.md`. Garde-fous (choix nommé du kit acceptable, ne pas toucher au validé) : `signaux-ia.md`.

## Briques libres repérées (sources seulement, aucune intégrée ; licence à revérifier avant de copier)
Licences lues sur les pages GitHub : PaperCSS (ISC, papier / dessiné main) ; wired-elements et rough.js (MIT, cadres et boutons crayonnés) ; NES.css (MIT, police Press Start 2P à vérifier) ; CSS-Pattern d'Afif13 (MIT, motifs CSS) ; Phosphor et Pixelarticons (MIT, icônes). Listes de signes « IA » à comparer : anthropics/skills `frontend-design` (Apache-2.0), Nutlope/hallmark, funboy322/avoid-ai-design, claudiusararu/unslop-ui-skill, Leonxlnx/taste-skill (MIT). Tampon et grain : les fabriquer (filtre SVG `feTurbulence`).
