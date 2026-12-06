---
name: maquette-canevas
description: "Faire, vérifier ou publier une maquette d'ÉCRANS cliquable (canevas claude.ai) avant de coder une appli ou un écran ; pas une maquette 3D physique (voir rendu-360-maquettes) ; à utiliser pour « fais la maquette », « points maquette »."
---

# Maquette d'écrans sur un canevas claude.ai (méthode Approtatio v9)

But : valider **avant le code** des écrans cliquables que l'utilisateur parcourt sur un canevas privé. Une référence (« comme Projet-R ») ne remplace pas la maquette. Textes : `ux-copy` ; relecture : `design-critique`, `accessibility-review` ; écrans Qt : `qt-ui-design`. Captures et tests d'une maquette dans un **agent** (plus de 2-3 captures). Le dossier d'exemple d'origine (`projet-a_appro\maquette\`) n'existe plus sur ce PC : reprendre la structure ci-dessous.

## 0. Qui fait la maquette
- **Première maquette ou changement majeur = Opus ultracode** (conversation Opus choisie au démarrage). Sur Sonnet : dire « maquette = Opus ultracode », écrire le brief dans `SUIVI.md` et s'arrêter ; si une maquette a quand même été faite sur Sonnet, le dire en tête du rapport et proposer une passe Opus avant de coder.
- **Changement léger sur maquette validée = Sonnet, puis l'agent `architecte` relit les captures.**
- Rapport : captures avant/après côte à côte, liste des changements (une ligne chacun), verdict d'`architecte` (2-3 lignes), écarts restants. Sans cela, pas « fait ».
- Pas de code d'interface tant que l'utilisateur n'a pas validé la maquette et répondu aux questions.

## 0 bis. Dégrossissage par esquisses (validé par l'utilisateur 05/12, À TESTER)
- Début de maquette (boîtes, emplacements, espacements du site) : d'abord des pré-formes floues, de petits dessins, plusieurs pistes côte à côte avec un élément par défaut pour comparer ; l'utilisateur choisit une piste.
- Puis plusieurs propositions dans la piste choisie (plus de propositions à chaque tour) ; il en choisit une ; on la prend, on l'améliore, elle est finie.
- Avant d'esquisser : regarder l'existant (mouvements, boutons, mises en page), licence vérifiée ; licence limitée = idée seulement, pas de copie.
- Essai : l'utilisateur n'est pas sûr que ça convienne partout ; s'il rejette ou si ça ralentit, retirer ce paragraphe.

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

## 3. Vérifier AVANT de publier
`./support.js` = `artifact-type/dc-runtime.js` de l'artefact (le lire avec `Artifact action: read`, le poser sous `support.js` à côté des planches). Servir en **http** : `cd maquette/project && python -m http.server 8765 --bind 127.0.0.1`. Tests **Playwright invisibles** : `p.chromium.launch(channel='msedge', headless=True)`, `PYTHONIOENCODING=utf-8`. Le logo `/_blob/...` n'existe que sur le canevas publié. Contrôles par planche :
1. Erreurs de console (`console`, `pageerror`) = 0.
2. Contenu coupé : `scrollHeight > clientHeight` (ou `scrollWidth`) sur les conteneurs `overflow: hidden` ; `$preview` doit contenir toute la planche. Mesurer la hauteur réelle sur les éléments feuilles, fenêtre à 1280 (le `scrollHeight` du document ne dit que la hauteur minimale du cadre).
3. Libellé qui change : mise en page stable ; pastille/bouton pouvant passer sur 2 lignes = `min-height` + `padding`, jamais `height` fixe.
4. Parcours cliqué de bout en bout (créer, modifier, annuler, rétablir, fenêtres, liens), erreurs relevées à chaque pas.
5. Fond sombre (Windows en mode sombre) : `rgba(0,0,0,0)` est **transparent** ; calculer le fond effectif en remontant les parents, chaque texte lisible.
Ne jamais se connecter à claude.ai pour « voir » la maquette : tout se teste en local.

## 4. Publier (outil Artifact)
- Première fois : `quickstart` (intent `design`) puis création ; l'artefact reste **privé**. Le lien va dans le CLAUDE.md du projet.
- Mise à jour d'une planche : `Artifact(action: publish, url: https://claude.ai/artifact/<id>, root: <...>\maquette, file_path: <chemin absolu>\maquette\project\v9_X.dc.html)`. **Ne pas** remettre cette planche dans `files` (erreur « appears more than once »).
- `project/canvas.json` seulement si la disposition ou les notes changent : `file_path` = `canvas.json`, `files` = les planches ; le relire avant et garder toutes ses clés (dont `attachments`).
- **Clés de `files` avec le préfixe `project/`** : `{"project/v9_X.dc.html": "project/v9_X.dc.html"}` (une clé sans préfixe crée un doublon et ne met pas à jour la planche ; le retirer avec `{"v9_X.dc.html": null}`).
- Après chaque envoi : `action: read` sur les planches envoyées, comparer le sha256 aux fichiers locaux ; `scope: files` pour repérer un doublon. Lire l'artefact avant le premier envoi d'une nouvelle conversation (sinon refusé). Noter la version dans le suivi.

## 5. Présenter à l'utilisateur
- **Questions numérotées** Q1, Q2… dans la note orange : un choix net, options et ma recommandation ; ce qui est décidé n'y figure plus.
- **Écarts maquette / plan** (écran ajouté, champ retiré) écrits dans `SUIVI.md` / la SPEC, sinon le code suivra l'ancien plan.
- **Thème sombre** vérifié (contrôle 5) ; l'appli finale reste claire.
- Deux lignes : lien du canevas, version, planches modifiées, questions en attente.
- **Tour de retours** : 1) noter ses réponses dans `SUIVI.md` / SPEC / CLAUDE.md du projet ; 2) modifier les sources, reconstruire, refaire contrôles 1-5 et parcours cliqué ; 3) publier une **nouvelle version** du même canevas ; 4) la note orange ne garde que les questions ouvertes (dernière note « maquette vX validée » quand tout est répondu) ; 5) deux lignes : lien, version, changements. Un exemple dessiné n'est qu'un exemple : ne pas le figer dans la SPEC sans le dire.
- Modifier les sources par Edit, ou par un script Python écrit avec Write (un heredoc bash transforme `\\n` en vrai retour à la ligne ; le Python Windows ne lit pas `/c/...`).
- **Ménage après validation** : 1) anciennes versions dans `maquette\_archive\<date>\` (jamais supprimer) ; 2) ne laisser que la référence et ce qui est en cours ; 3) retirer les liens morts ; 4) en tête de `SUIVI.md`, bloc « MAQUETTE QUI FAIT FOI » (fichier ou lien du canevas + version, ce qui est archivé, ce qui reste) ; 5) doute sur la référence : capture à l'utilisateur avant de dessiner.
- **Point maquette** (Opus ultracode, vraie appli lancée, captures, comparaison, maquette mise à jour) à proposer à la fin d'un jalon touchant 3 écrans ou plus.
