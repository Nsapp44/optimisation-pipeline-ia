# Construction et finition d'un bouton

Quand la lire : AVANT de coder un bouton, surtout s'il est fait de plusieurs pièces ou s'il a un geste. Forme : `forme-bouton.md`. États, recette : `boutons.md`. Preuve par l'image : § g. Rapport : `livrable.md` point 9.

Contre-exemple (bouton « joint en biais » 84, 05/12/2026) : déplacement de 3 px, filet clair entre les deux pièces, bloc rouvert dès le relâchement. Le message « au clic, les pièces s'assemblent en une seule » ne se voyait jamais.

Les règles marquées **(maison)** n'ont aucune source publiée : ce sont nos seuils, à corriger si les bandes d'images montrent autre chose. Les sources citées ont été reformulées, pas copiées.

## a. Pièces sans filet
Cause : le navigateur adoucit le bord de chaque forme séparément. Deux bords adoucis posés l'un contre l'autre laissent passer le fond : un filet clair. Source : https://neugierig.org/software/chromium/notes/2010/07/clipping.html

Le « joint fin » voulu au repos (`forme-bouton.md`) reste permis. Le filet interdit est celui qui reste quand les pièces sont censées ne faire qu'une.

Remèdes, du plus sûr au moins sûr :
1. À l'état assemblé, **une seule surface** ou un seul chemin SVG (les pièces séparées n'existent que pendant le geste).
2. Un **chevauchement de 0,5 à 1 px**, de la même couleur.
3. Une **pièce de fond pleine** derrière les deux, de la même couleur.

- À éviter : `shape-rendering: crispEdges` (les diagonales deviennent crénelées).
- Animer un `polygon()` : même nombre de points dans les deux états, sinon pas de transition. Source : https://web.dev/learn/css/paths-shapes-clipping-masking
- Contrôle : mesure du filet par différence de pixels (§ g).

## b. Micro-interaction : les chiffres
| Quoi | Valeur | Source |
|---|---|---|
| Échelle à l'appui | `scale` 0,95 à 0,98 | Emil Kowalski, https://emilkowal.ski/ui/7-practical-animation-tips |
| Durée de l'appui | 100 à 160 ms | |
| Petits éléments | 125 à 200 ms | |
| Reste de l'interface | moins de 300 ms | |
| Seuil « immédiat » | au-delà de 200 ms, l'interaction ne paraît plus immédiate | Rauno Freiberg |
| Jetons de départ | rapide 120-160 ms, moyen 200-260 ms | (maison) |
| Repères Material | court 50-200 ms, moyen 250-400 ms | https://m3.material.io/styles/motion/easing-and-duration |

- La sortie est plus rapide que l'entrée.
- Décalage de 30 à 80 ms entre deux éléments qui bougent l'un après l'autre.
- Jamais d'`ease-in`. Courbe de sortie : `cubic-bezier(0.23, 1, 0.32, 1)`.
- L'enfoncement de 1 px de `boutons.md` reste un simple retour d'appui : il ne porte pas le sens (voir e).

## c. Ressorts `linear()`
- Générateur de Jake Archibald (Apache-2.0, à citer dans le code) : https://github.com/jakearchibald/linear-easing-generator
- Il donne la **durée réelle jusqu'à l'arrêt** : la reprendre telle quelle. Un ressort coupé trop tôt est raté.
- Limite : si le geste est interrompu, CSS repart brusquement de la valeur en cours, sans garder l'élan. Source : https://www.joshwcomeau.com/animation/linear-timing-function/ . Donc pas de ressort long sur un geste qu'on interrompt souvent.
- Toujours un repli :
```css
.btn { transition: transform 160ms cubic-bezier(0.23, 1, 0.32, 1); }
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timing-function: linear(0, 1)) {
    .btn { transition: transform <durée du générateur> linear(<points du générateur>); }
  }
}
```

## d. Souris et toucher
- Survol seulement sous `@media (hover: hover) and (pointer: fine)`.
- L'appui passe par `:active` et la classe `.is-press` (posée en JS au `pointerdown`), jamais par le survol.
- **(maison)** Au toucher, l'état clé (ex. pièces assemblées) doit **TENIR ~250 à 400 ms après le relâchement**. Sur le bouton 84, le bloc se rouvrait en moins de 100 ms : on ne voyait rien. Moyen : retirer `.is-press` avec un délai, ou jouer une animation qui va au bout.
- Mouvement réduit : garder le **message** du geste. État assemblé affiché sans trajet + fondu court, pas « rien ».

## e. Amplitude **(maison)**
- Un déplacement qui **porte le sens** (le geste signature) fait **≥ 8 px à 1440** et **≥ 6 px à 375**, ou **≥ 20 % de la dimension de la pièce**.
- En dessous, il est invisible (les 3 px du bouton 84).
- Si la place manque, changer de geste (rotation, masque, pièce plus grande) plutôt que réduire l'amplitude.

## f. Finition **(maison)**
- **Alignement optique** du libellé sur une forme biseautée : centrer sur la surface visible, pas sur la boîte. Décaler à l'œil, vérifier en gros plan.
- **Angles nets à 2×** : capture à `device_scale_factor=2`, zoom sur chaque coin et chaque coupe ; ni flou ni marche d'escalier.
- **Focus visible qui suit la forme** : l'anneau a la même silhouette que le bouton. Attention : `clip-path` rogne le `box-shadow` de son propre élément ; dans ce cas, l'anneau est une pièce de même forme, un peu plus grande, placée dessous. Jamais un rectangle autour d'une forme coupée.
- **Gros plan à 375 px avant de publier** : contrôle de finition ; une piste n'est jamais moins propre que le bouton « par défaut ».
- **Les 9 états** de `boutons.md` §1, tous présents ; le geste ne doit en casser aucun (chargement, désactivé, sélectionné).

## g. Geste filmé (règle dure)
S'applique à toute forme finie, pas aux pré-formes floues.
Pas de bande = pas de proposition. Un état figé ne prouve pas un geste (bouton « joint » 84, 05/12/2026 : jamais filmé, message invisible).
- **Une bande d'images par forme**, avant toute proposition : repos, survol, appui +20 / +60 / +150 ms, relâché +100 / +300 / +600 ms.
- **Deux bandes** : à la souris (1440) ET au toucher (375, sans survol).
- **Méthode** (Playwright) : déclencher d'abord l'état (survol, appui), PUIS mettre en pause `document.getAnimations()` et fixer `currentTime = t` sur chacune, puis capturer (une transition n'y figure qu'une fois lancée). Images du relâché et tenue faite par un délai JS : captures chronométrées (chaque capture ajoute un peu de retard).
- **Piège** : passer `animations: 'allow'` explicitement à chaque capture ; avec `'disabled'`, Playwright fige les animations et la bande ment.
- **Mesure du filet** : différence de pixels entre l'état assemblé et une version à pièce unique du même bouton ; le long du joint, l'écart doit être nul ou invisible en gros plan ×2.
- **Rapport** : écrire la phrase « ce que dit le clic » (ex. « les deux pièces n'en font qu'une ») et nommer l'image où elle se voit, à la souris et au toucher. Si aucune image ne la montre, la forme n'est pas proposée.
- Regarder chaque bande soi-même avant de la rendre.

## Avant de dire « construit »
- [ ] Filet mesuré (a, g).
- [ ] Amplitude aux deux largeurs (e).
- [ ] Tenue au toucher et mouvement réduit (d).
- [ ] Ressort et son repli (c).
- [ ] Finition en gros plan (f).
- [ ] Deux bandes faites et regardées (g).
