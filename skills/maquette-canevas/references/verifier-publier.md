# Vérifier puis publier le canevas

Quand la lire : avant chaque envoi d'une planche, et pour créer ou mettre à jour l'artefact.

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
