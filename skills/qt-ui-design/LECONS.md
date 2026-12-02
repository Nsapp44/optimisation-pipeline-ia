# Leçons projet-a — PySide6 / Qt Widgets

Ajout maison au skill (le texte d'origine, `SKILL.md`, n'est pas modifié). Tiré de la refonte d'Approtatio
(maquette v9, 10/10/2026, retours de l'utilisateur). À appliquer à toute la suite : Projet-R, Projet-H, Projet-C, Approtatio.
Chaque règle : **quoi** — pourquoi.

## 1. Tableaux (`QTableView`) — la plainte n° 1

- **Peindre soi-même le fond de toute la ligne** dans le délégué (sélection claire, survol plus pâle) ; retirer
  `State_Selected`, `State_MouseOver`, `State_HasFocus` de l'option avant de laisser Qt dessiner.
  — le style natif met une barre de sélection **dans chaque case** : illisible, « imbitable ».
- QSS : `selection-background-color: transparent; outline: 0; border: 0` sur `::item`, `setShowGrid(False)`.
  — sinon un contour pointillé et la sélection native reviennent par-dessus.
- **Pas de défilement automatique au clic** : `setAutoScroll(False)`, pas de `scrollTo` sauf si la ligne n'est pas
  visible ; défilement `ScrollPerPixel`. Une barre d'actions de hauteur fixe (« Aucune ligne sélectionnée »), jamais
  masquée / affichée, sinon la vue saute.
  — la vue qui bouge sous le clic fait perdre la ligne visée.
- **Lignes fines et discrètes** : un trait bas de 1 px très pâle (#E1E9EF sur blanc), en-tête clair (#EEF4F9, texte
  petrol 12/600), pas de plein bleu. Focus clavier : contour 2 px sur la seule cellule courante.
- **Dates sur une seule ligne**, `setWordWrap(False)` : « Aujourd'hui », « 09/10 » (année en cours), « 09/10/25 »
  sinon ; date complète en infobulle et dans l'éditeur. — « 09/10 · aujourd'hui » sur 2 lignes agrandit la ligne.
- **Colonne Note bornée** : largeur mini, `ElideRight`, texte complet en infobulle. Colonnes fixes pour le reste,
  une seule colonne `Stretch` (la désignation, mini 140 px). — une note longue ne doit pas dicter la largeur du tableau.
- Tenir sur 1280 px à 150 % (≈ 853 px logiques) : défilement horizontal propre plutôt que des colonnes écrasées.

## 2. Erreurs de saisie

- **Champ fautif bordé de rouge** (propriété dynamique `erreur="true"` + QSS + `unpolish` / `polish`), **astérisque
  rouge** sur les champs obligatoires, message **sous le champ** avec une icône. Effacé dès la frappe.
  — l'utilisateur doit voir *quel* champ pose problème, pas lire un bandeau en haut de page.
- **Le message donne un exemple** : « Lien non valide. Collez l'adresse complète de la page, par exemple
  https://www.exemple.fr/article (sans espace). » — dire ce qui est attendu, pas seulement ce qui est faux.
- **Tout ce qui rate a son message** (décidé par l'utilisateur le 10/10) : quoi, pourquoi, comment s'en sortir. Jamais de
  refus silencieux ; chaque erreur connue a sa réponse préenregistrée (pop-up ou message d'erreur).
- **Cellule de tableau refusée** : l'éditeur reste ouvert, bord rouge et bulle sous la cellule ; pas de bandeau.
- **Bandeaux fermables** (croix de 28 px, nom accessible « Fermer le message »). Info et succès se ferment seuls
  après ≈ 5 s ; avertissement et erreur restent jusqu'au clic, et l'erreur part au prochain succès.
  — une erreur qui reste à l'infini est pire que pas d'erreur : l'utilisateur ne sait plus si c'est d'actualité.
- Toujours **icône + texte + couleur**, jamais la couleur seule.

## 3. Petits dialogues, nombres, enregistrement

- **Pas de flèches de `QSpinBox`** : `NoButtons` entre deux vrais boutons **−** / **+** de 38 px (auto-répétition,
  infobulles « Retirer 1 » / « Ajouter 1 »), molette et flèches clavier gardées.
  — flèches laides, minuscules, et parfois **non cliquables** avec le style natif. Tester par un vrai clic.
- **Durées en `j / h / min`** (trois champs de 72 px, normalisés : 90 min → 1 h 30), **1 j = 24 h** ; le modèle garde
  des heures décimales, la conversion reste côté interface.
- **Dialogue modèle** : largeur 440, marges 24, filet de couleur 3 px en haut, titre 18/600, sous-titre 12, libellé
  au-dessus du champ (38 px), aide dessous, `[Annuler] [Primaire]` à droite, seul le primaire est `default`.
- **Enregistrement automatique et visible** : « ✓ Enregistré automatiquement · 14:32 » dans l'en-tête, petit signal
  vert ≈ 1,2 s après chaque action, pas de bouton Enregistrer, pas de question en quittant. Échec : « ⚠ Non
  enregistré : le fichier est inaccessible ». — un simple « ● Enregistré » ne rassurait pas.

## 4. Thème sombre de Windows — le piège de fond

- **Toujours** `app.setStyle("Fusion")` + `QPalette` claire **complète** (Window, WindowText, Base, AlternateBase,
  Text, Button, ButtonText, ToolTipBase / Text, Highlight, HighlightedText, PlaceholderText, Link, Light … Shadow, et le
  groupe Disabled). — on ne se fie jamais aux couleurs du système.
- **Piège Qt ≥ 6.8** : `QStyleHints.setColorScheme(Light)` suivi d'un `return` (« c'est réglé ») empêche Fusion
  d'être appliqué ; c'est alors le style natif **windows11** qui dessine : barres bleues par case, flèches de
  `QSpinBox` cassées. Garder `setColorScheme(Light)` **et** appliquer Fusion + palette ensuite, sur toutes les versions.
- QSS : `background` **et** `color` fixés sur chaque widget stylé (QDialog, QMessageBox, QMenu et `::item:selected`,
  QComboBox QAbstractItemView, QCheckBox, QToolTip, QScrollBar, listes, arbres, calendrier). Jamais de couleur « par défaut ».
- **Vérifier chaque écran, dialogue et popup avec Windows en sombre** (et en contraste élevé) avant de livrer.
  Test : forcer une palette sombre avant la mise en place de l'appli → `Base` reste blanc, `grab()` sans fond noir.

## 5. Contrastes (WCAG)

- Texte secondaire : **#55616A** (6,4:1 sur blanc). **#767676 échoue** sur les fonds teintés (4,1:1 sur #EEF4F9).
- **Un bleu décoratif (#38A0D8, 2,9:1 sur blanc, 2,4:1 sur #DEEAF6) ne sert jamais seul** pour un texte, un bord de
  champ ou un focus : réserver au décor (vague, barres). Accent lisible : #2B86BD (4,0:1, éléments non textuels
  seulement) ; focus et titres en bleu pétrole #216885.
- **État neutre ou en veille** (icône grisée, En stock) : un gris doit rester **≥ 4,5:1** sur son fond.
  Mesuré : #5A6B78 sur #DEEAF6 = 4,52:1 ; en sombre #7C99A6 sur #1E2A31 = 4,87:1.
  — « grisé » ne veut pas dire « illisible ».

## 6. Méthode

- **Maquette d'abord, validée par l'utilisateur, avant de coder** un écran (une référence « comme Projet-R » ne la
  remplace pas). Sur la maquette, des **questions numérotées** (Q1, Q2 …) pour chaque choix incertain ; **ne coder la
  partie concernée qu'après la réponse**. — sans elle, on code « à vue » et il reste des choses bizarres.
- **Avant de dire « fini » sur un écran** : le lancer et le regarder (`widget.grab().save("x.png")`, même en
  `QT_QPA_PLATFORM=offscreen`), comparer à la maquette : lisibilité, alignements, textes coupés, états vides et d'erreur.
- Tester les boutons par un **vrai clic** (`QTest.mouseClick`), pas en appelant le slot ; ids du modèle en `Signal(int)`.
- Un test qui ne passe qu'avec une exception ou un cas spécial : **ne pas contourner**, trancher avec l'utilisateur.

## 7. Ne pas laisser de traces sur le PC (l'utilisateur, 11/10 : « je déteste ça »)

- **Aucune accumulation dans `%APPDATA%`, `%LOCALAPPDATA%`, `%TEMP%` ou ailleurs** : sauvegardes, caches, miniatures,
  journaux, fichiers temporaires. Par défaut **une seule copie par élément, remplacée à chaque fois**, pas d'historique.
- **Tout ce qu'on crée pour un projet / un fichier est supprimé avec lui** (sauvegarde d'urgence, cache, photos extraites).
- Fichiers temporaires supprimés aussitôt après usage ; journaux limités en taille (rotation) ou absents.
- À chaque nouvelle fonction qui écrit sur le disque, se demander : « qui nettoie ça, et quand ? ». Plafond ou
  suppression prévus dans la conception, pas ajoutés après.
- Un installeur / une désinstallation propre : rien ne reste dans le registre ni dans les dossiers utilisateur.

**Dosage (l'utilisateur, 11/10)** : le but n'est pas le zéro absolu, c'est de ne jamais « gonfler » sans qu'il le sache.
- **Tolérable** : quelques Mo au total pour une dizaine de projets (< ~10 Mo), stable dans le temps.
- **À corriger** : tout ce qui **grandit sans limite** (par jour, par ouverture, par modification) ou atteint des dizaines
  de Mo ; viser « pas 1 Go après un mois d'usage normal ».
- Donc : un plafond ou un remplacement (pas de « un fichier de plus à chaque fois »), et dans le doute, estimer la
  taille par projet et par mois dans la conception. Une photo / un fichier gros = le dire à l'utilisateur avant de le stocker.
