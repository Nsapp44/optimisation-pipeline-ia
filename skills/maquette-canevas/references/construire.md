# Construire les planches du canevas

Quand la lire : pour créer ou modifier les sources d'une maquette sur canevas (générateur, socle commun, format `.dc.html`).
Structure à suivre (voir les sections ci-dessous).

## 1. Sources
- **Un générateur Python par planche** : `v9_X.py` écrit `project/v9_X.dc.html` (`python v9_X.py`, dans `maquette/`).
- **Un socle commun** (`v9_common.py` + `common.py`) : jetons de couleur, cadre d'écran (`page_v9` : écran 1280 px ; `board_v9` : planche libre), bandeaux, en-tête, onglets, helpers `btn(label, icon, primary, href, onclick)` et `ic(name)` (SVG). Ne jamais recopier un style d'une planche à l'autre.
- **Gabarit** `T(_tpl, **kw)` : remplace chaque `[[k]]` par `kw[k]` (`s.replace('[[' + k + ']]', str(v))`). Les `{{...}}` sont réservés au moteur. Après chaque génération, `grep -c "\[\[" project/v9_X.dc.html` doit donner `0`.
- **`project/canvas.json`** = index du canevas (planches `x, y, w, h, title`, `is_interactive: True`, `expand: 'fill'` ; notes ; `order`), écrit par `write_index_v9(horodatage)`. Rangées de 3 planches (x = i × 1360, y = hauteur max de la rangée + 120). Une **note orange** porte les questions numérotées Q1, Q2… Garder l'ancienne version dessous pour comparer. `maquette/project/` ignoré par git (sources `.py` versionnées, pas les `.dc.html`).

## 2. Format `.dc.html`
- Une planche = `<x-dc>` (HTML + styles) puis `<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":N}}'>` avec `class Component extends DCLogic` ; JS classique, **sans import ni TypeScript** ; `this.state` / `this.setState` propres à chaque planche.
- Trous = **chemins pointés** `{{a.b}}`, jamais d'expressions : tout calcul dans `renderVals()`. Événements : `onClick="{{fn}}"`.
- Boucles et conditions sans élément enveloppe : `<sc-for list="{{rows}}" as="r" hint-placeholder-count="0">`, `<sc-if value="{{open}}" hint-placeholder-val="{{false}}">`.
- Lien entre planches : `<a href="v9_Autre.dc.html">` stylé en bouton. Pas de ` ` dans le JS généré : `String.fromCharCode(160)`.
- La maquette montre le comportement réel (annuler/rétablir, enregistrement auto, états vides, erreurs, dialogues), pas de bouton « qui n'existera pas ».
- Détail du format : `Artifact action: read, url, path: "artifact-type/reference/format.md"`.
