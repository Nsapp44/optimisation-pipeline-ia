---
name: codex-gpt
description: "Dialoguer avec GPT via Codex (modèles gpt-6.2-astra / gpt-6.2-sol) : TOUTE image (décor, fond, illustration, texture, icône, planche), GIF/MP4, second avis CAO, tests de lumière. Pour une image, j'appelle GPT d'office ; s'il ne répond pas ou si le quota est épuisé, je le dis explicitement à l'utilisateur. Modélisation par GPT : en discussion, rien de figé."
---

> **Autorisation durable (l'utilisateur 16/11/2026)** : quand une vidéo, un motion ou une maquette a besoin d'un visuel que je n'ai pas (décor, illustration, fond, texture, icône, ambiance), j'appelle GPT moi-même (`_codex/appel.ps1 -Image`, en arrière-plan), sans redemander. Ensuite je détoure/assombris/anime moi-même (calques, GSAP, Blender). Règles inchangées : 1 appel à la fois (3 max), vérifier les processus après, montrer le résultat à l'utilisateur avant de figer, image générée seulement (jamais d'image protégée en entrée). Hors visuel de design (CAO, code) : toujours sur demande.

## Mise à jour du 19/11/2026 (l'utilisateur) : Codex/GPT a une place importante
- Meilleur que Claude en images, vidéos et surtout modélisation ; testé aussi en lumière. **Appel au besoin.**
- **Toute image : j'appelle GPT.** S'il ne répond pas (fichier réponse vide, message « usage limit … try again at HH:MM »), je le dis explicitement à l'utilisateur : plus de pile = quota à 100 %. Pas de relance en boucle, pas de dessin de remplacement sans le signaler.
- **Modèles : toujours les dernières versions, `gpt-6.2-astra` et `gpt-6.2-sol`** (`appel.ps1 -Modele`). gpt-6.1-sol, 6.1-terra = repli seulement. Jamais gpt-6-sol.
- **Modélisation : en discussion avec l'utilisateur, aucune règle figée ici ; attendre qu'il revienne.** La règle Opus 13/11 (modeleur-blender/architecte) reste valable en attendant.

# Parler à GPT par le CLI Codex

**Codex comme exécutant, relecteur ou chercheur-web (code, revue, quota, rôles `cx.sh`) : lire d'abord `EXECUTANT.md` (même dossier).** Le reste de ce fichier = dialogue image / CAO.

l'utilisateur a un abonnement ChatGPT ; `codex` y est connecté (vérifié le 10/10/2026, codex-cli 0.162.1, « Logged in using ChatGPT »).
**Jamais d'identifiants dans le chat ni dans un fichier** : on utilise seulement l'outil déjà connecté.

## Règle de validation (l'utilisateur, 10/10)
**GPT peut se tromper ; je peux me tromper en le jugeant.** Après avoir obtenu ce qu'il me faut, **je montre les images / résultats
à l'utilisateur** (SendUserFile) avec mes remarques (bon / faux point par point) et j'attends sa confirmation avant de
modéliser ou de figer une décision. Pas seulement à la fin : de temps en temps, dès qu'un résultat sert de base.

## Limite de la version actuelle (mesuré le 10/10/2026, Windows)
Codex impose une **sandbox en lecture seule** et bloque les commandes shell du modèle (« rejected: blocked by policy »),
quelles que soient les options (`-s workspace-write`, `--add-dir`, `-c sandbox_permissions=…`). **Il ne peut donc ni lire ni
écrire dans le dossier du projet.** Il ne voit que le texte de la consigne (stdin) et les images `-i`.
Seul contournement = `--dangerously-bypass-approvals-and-sandbox` (accès total au PC) : **jamais sans accord explicite de l'utilisateur.**

## Solution : le script injecte le contexte (zéro token de ma conversation)
Dans le dossier du projet, créer `_codex\` avec :
- `base_fiche.txt` : fiche des cotes faisant foi + interdits + style (en anglais), réutilisée à CHAQUE appel ;
- `appel.ps1` (modèle : `<projet>\_codex\appel.ps1`, à copier) : concatène fiche + `.md` choisis + tâche, joint
  les images, lance Codex, affiche la réponse en UTF-8 et copie le PNG généré dans `ref\gpt_<Nom>.png`.
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File _codex\appel.ps1 -Tache _codex\tache_x.txt -Docs DESIGN.md,SUIVI.md `
   -Images ref\gpt_planche_ortho_v1.png,Schemas\v4.png -Nom planche2 [-Image]
```
- `-Docs` : fichiers du projet à envoyer en entier (lus par le script, **je ne les relis pas** ; ne pas en mettre plus que nécessaire :
  chaque Ko part en tokens GPT à chaque appel). `-Image` : demande `image_gen` et récupère le PNG.
- `-ExecutionPolicy Bypass` (portée du processus seulement) est nécessaire : la politique PowerShell bloque `appel.ps1`. `-Docs`/`-Images` : listes séparées par des virgules (le script les découpe).
- Lancer en **arrière-plan** (`run_in_background`) : 2 à 6 min pour une image. Ne pas surveiller, attendre la notification.
- Quand une information du projet change (cotes…), **mettre à jour `base_fiche.txt`** : c'est la mémoire de GPT.
- Les cotes écrites en texte **priment sur les images** (un ancien PNG à 110 de profondeur lui a fait lire 110 au lieu de 114).

## Choix du modèle (l'utilisateur, 10/10/2026)
« Le 5.6 est un peu faible. » `appel.ps1 -Modele` : **`gpt-6.2-astra` / `gpt-6.2-sol` par défaut (l'utilisateur 19/11 : toujours les dernières versions ; gpt-6.1-sol en repli, jamais gpt-6-sol)** (testé, répond), `gpt-6-astra` selon le besoin
(l'utilisateur teste lui-même), `gpt-5.6-*` seulement pour du code ou des questions simples. Liste : `~/.codex/models_cache.json`.
Pas d'accès complet au PC (pas de bypass) : le contexte passe uniquement par le script (`-Docs`, fiche, `-Images`) ; si GPT
manque d'un document, c'est à moi de choisir lequel lui joindre.

## Détails de l'appel
- `codex.cmd` (pas `codex`, ni `npm` : PowerShell bloque les `.ps1`) ; PATH à compléter : `$env:Path += ";C:\Program Files\nodejs;$env:APPDATA\npm"`.
- Consigne par stdin (`-`) ; `-o fichier.txt` écrit sa dernière réponse ; relire avec `Get-Content -Encoding UTF8` (sinon mojibake).
- Images : outil `image_gen` ; PNG dans `~/.codex/generated_images/<session>/exec-*.png` ; **je le copie moi-même** (le script le fait).
- Coût mesuré : ~15 à 30 k tokens GPT par appel (fiche + docs + image). Texte seul = beaucoup moins qu'une image.

## Bien lui parler (il faut des prompts techniques)
- Un prompt = **un seul livrable** (une vue, une question). Sinon il bâcle.
- Base commune en anglais (dans `base_fiche.txt`) : produit, cotes en mm, matière/fabrication, **interdits**, style (orthographique,
  fond blanc, cotes lisibles).
- Corrections : « Edit the attached image (image 1 = your previous sheet). Keep … Apply ONLY: 1) … 2) … » — numéroter,
  demander de **garder tout le reste**. Il a besoin de corrections précises par vue (ex. quelle couture, quelle cote lue de travers).
- Il ignore des consignes ou lit mal une cote : **vérifier point par point** chaque image avant de la juger bonne, dire à l'utilisateur ce qui manque.
- **Économie** : plan texte d'abord (« liste les vues et cotes que tu vas dessiner, signale les manques »), corriger le plan, puis UNE image,
  puis corrections ciblées (jamais refaire tout de zéro). S'il y a une contradiction entre fiche et référence visuelle, la
  trancher avec l'utilisateur AVANT l'image.
- Il pose lui-même ses réserves (ex. « disposition des couvercles fausse ») : les lire dans sa réponse.

## Pour la modélisation CAO
GPT est très fort sur certains points (géométrie, API, méthode) : **lui poser les questions de modélisation difficiles**
(ordre des fonctions, congés qui échouent, épaisseurs aux angles, stratégie d'esquisse) en collant l'extrait de code dans
`-Docs`/la tâche, avant d'insister seul. Confronter sa réponse à `architecte` / aux vérifications (volumes, sonde.py) : ne rien appliquer sans contrôle.

## Journal
Noter dans le `DESIGN.md` du projet : prompt envoyé (nom du fichier `_codex\tache_*.txt`), image obtenue (chemin), verdict de l'utilisateur.

## Dialogue de modélisation avec GPT (appris le 10/10/2026, Di'lib'kette ; l'utilisateur : « tu apprends à discuter avec lui »)
l'utilisateur veut des **allers-retours**, pas une question isolée : GPT a des idées de modélisation que je n'ai pas, moi je relis et je teste.
1. **Lui donner de quoi répondre** : `-Docs` = mon script de construction en entier + `swlib_api.txt` (signatures de ma bibliothèque,
   `grep "public .*("`) ; `-Images` = la référence **et** mon rendu actuel (g_avant / g_iso). Il ne lit pas mes fichiers : tout passe par le script.
2. **Dire ce qui ne va pas, avec les mots de l'utilisateur** (« presque que concave, 1 cm de plat au milieu »), mon état actuel (rayons posés,
   ce qui échoue) et mes contraintes dures (épaisseurs, fenêtre, fente…). Il chiffre alors honnêtement : il a refusé R35–R40 en
   montrant que l'ouverture tombait à 46 mm au lieu de ≥ 60.
3. **Demander 4 livrables** : (A) cotes lues sur la référence, (B) méthode dans l'ordre + pourquoi robuste + alternatives rejetées,
   (C) **code C# compilable** dans mon style (`sw.*`, mm) avec les prédicats de sélection d'arêtes, (D) mesures de vérification.
   Lui demander explicitement **quelle fonction de l'API utiliser** (ex. `InsertCombineFeature`, loft avec guides, congé rayon variable).
4. **Relire, ne pas coller** : compiler, construire par étapes, mesurer les épaisseurs (Mesure.exe), regarder la capture ; si ça échoue,
   lui renvoyer **l'erreur exacte et les coordonnées** (« fillet failed sur l'arête X, Y, Z ») et redemander une variante. Plusieurs tours.
5. **Il ne peut pas tout voir** : il le dit (« pas validé dans SolidWorks », « rayons 3D non identifiables ») ; ses réserves sont utiles
   (ex. incompatibilité de cotes qu'il a trouvée sur la sortie de vis). Les relever et les trancher avec l'utilisateur.
6. Deux appels en parallèle sont possibles (rayons chiffrés + script) ; lancer avec `run_in_background` **sans `&`** dans la commande
   (sinon le processus s'arrête avec le shell et la réponse reste vide).
7. À la fin d'un chantier, noter ici ce qui a marché (méthode retenue, pièges de l'API) pour la fois suivante.
8. **`base_fiche.txt` = source unique des décisions** : la mettre à jour après chaque décision de l'utilisateur (et garder l'ancienne en `_avant`).
   Quand GPT signale une « contradiction » ou refuse de coder (Astra, 10/10 : Y=102 vs 80, joues 4 vs 10), **comparer d'abord fiche et code** :
   la fiche périmée est la cause habituelle. Lui répondre par la décision (« voici ce qui est retenu »), comme dans une revue de conception,
   en précisant ce qui est **hors périmètre** (ne pas rouvrir), et lui dire « si une valeur manque, pose une hypothèse en une ligne et continue ».
9. Dire à GPT **ce que ma bibliothèque sait faire** (congé uniforme seulement, pas de loft…) pour qu'il choisisse une méthode réalisable.
10. **Quota ChatGPT** : l'appel échoue avec « usage limit … try again at HH:MM » (10/10, après ~5 appels Astra en 1 h) et écrit un fichier réponse vide.
   Lire la fin du `.output` avant de croire à un bug de chemin ; ne pas relancer en boucle : avancer seul et reposer la question à l'heure indiquée.
   Les chemins de `-Docs/-Images/-Tache` sont relatifs à la racine du projet (pas à `_codex`).

## Animer des images / GIF (veille du 08/11/2026, à re-vérifier avant d'y compter)

- **ChatGPT Images 2.6 (04/11/2026)** : GIF en boucle depuis un prompt ou une photo, via l'interface web. Mécanisme : une planche de poses (< 16 images) puis du code qui assemble ; basse résolution. Pas de vidéo (Sora fermé).
- **(OBSOLÈTE depuis le test du 18/11/2026, voir section « Modèles et capacités vérifiés ») Codex CLI avec connexion ChatGPT : GIF inutilisable** (erreur 400 « GIF output is not enabled », issue openai/codex #59890, CLI 0.167). L'outil d'image reste sur gpt-image-2. À re-tester aux prochaines versions. **Re-testé 03/12/2026 sur CLI 0.170.0 : toujours 400** (flag `features.image_generation_animation` « under development », issue #59890). Repli : planche 4x2 par `image_gen` puis assemblage PIL.
- **API (clé payante, NON testé par nous)** : modèles `gpt-image-2.6-sunburst` / `-flare`, `output_format: "gif"`, `frame_count` 2-16, `frame_duration_ms`. Format de retour et frames séparées inconnus.
- **Méthode qui marche déjà** : planche de sprites 4x2 par `appel.ps1 -Image` (dernière pose proche de la première), découpe en PNG par script Pillow, montage ffmpeg. Fond transparent : fond uni puis retrait chroma (le skill `$imagegen` de Codex le fait ; pas de vrai alpha).
- Licence : sorties à l'utilisateur d'après des résumés de juristes, conditions OpenAI non lues ; relire openai.com/policies avant publication commerciale.

## Modèles et capacités vérifiés (18/11/2026, codex-cli 0.170.0, connexion ChatGPT)
Modèles listés (`~/.codex/models_cache.json`) : gpt-6.2-sol, gpt-6.2-astra, gpt-6.1-sol (ancien défaut), gpt-6.1-terra, gpt-6-astra/-sol/-luna, gpt-5.6-sol/-terra/-luna. Noms exacts, `appel.ps1 -Modele <nom>` accepte tous. Testés et OK : 6.2-astra, 6.2-sol, 6.1-sol, 6.1-terra (les autres non testés) ; gpt-6-sol reste exclu.
Même prompt (chat noir dans un hublot de machine à laver), un appel à la fois :
| Capacité | 6.2-astra | 6.2-sol | 6.1-sol | 6.1-terra |
|---|---|---|---|---|
| Image fixe | 56 s, OK | 41 s, OK | 51 s, OK | 41 s, OK |
| GIF animé réel | OUI, 8 images 437 px, 320 ms, boucle, 625 Ko (81 s) | OUI, 8 images 437 px, 170 ms, boucle, 1,06 Mo (121 s) | non testé | NON (Pillow absent) : rend à la place une planche de poses |
| Planche 2x4 | non demandée | non demandée | non testé | OUI, très cohérente (même chat, même cadre, 67 s) |
| MP4 | OUI (H.264, 2 s, 8 i/s, ffmpeg dans son sandbox ; 95 s) | non testé | non testé | non testé |
- **Nouveauté** : Codex sait maintenant ÉCRIRE des fichiers dans le dossier racine du projet (GIF, MP4 : il les génère par code à partir d'images `image_gen`), contrairement à la limite « lecture seule » ci-dessus (à re-vérifier avant de s'y fier). Les fichiers sortent à la RACINE du projet (pas dans `ref\`) : les déplacer. Le script ne les copie pas (il ne copie que le PNG `image_gen`, qui est ici une vignette intermédiaire).
- Images : même qualité visuelle perçue entre modèles (pas de différence nette sur une scène simple). GIF/MP4 : l'animation est une suite d'images génératives (chat qui se redresse, cligne), pas de vrai mouvement fluide ; basse résolution.
- Choix (19/11 : dernières versions) : image/planche/lumière = 6.2-astra ou 6.2-sol ; GIF/MP4 = 6.2-astra (le plus rapide des deux qui ont réussi). Quota non mesuré.
- `-Fiche` ne prend qu'un chemin relatif à `_codex\` : pour une fiche ailleurs, `..\..\` jusqu'au dossier voulu.
 - Essais : `~\Desktop\Projet\Opti\laverie\video_horreur\gpt_test\`.

## Leçons laverie du 19/11/2026 (GIF hublot, test Astra)
- **GIF dans un décor** : demander 8 images, boucle (dernière pose proche de la première), fond = l'intérieur du hublot ; Astra rend un vrai GIF (≈ 437 px) ; Terra rend seulement une planche. Le montrer à l'utilisateur avant toute intégration (flipbook Blender seulement après son accord) ; pas de chat 3D.
- **Appels SÉQUENTIELS** : deux `appel.ps1 -Image` en parallèle = le script copie le mauvais PNG (même dossier `generated_images`). Un `Start-Process` + `Wait-Process` par appel (voir `_codex/lot_machine_studio.ps1`).
- **Conso** : ~14-20 k tokens GPT par appel (fiche + images), non confirmé par un compteur ; à remonter à Pipeline Audit. Relever le quota avant/après un lot.
- **Test « Astra image + bpy en 1 jet »** : demander à GPT une image ET un script bpy de l'asset à partir de la photo ; fiche SANS texte à lire dans l'image (il le recopie) ; la comparaison avec nos rendus n'est PAS équitable (1 jet de GPT contre plusieurs itérations chez nous) : le dire à l'utilisateur.
- Lumière : comparer toujours dans un studio neutre isolé (`studio_rouille_lumiere.py`), jamais avec l'ancien `asset_studio.py`.
