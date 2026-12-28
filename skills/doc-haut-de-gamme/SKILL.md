---
name: doc-haut-de-gamme
description: "À charger AVANT de produire ou de retoucher tout document haut de gamme destiné à un client ou à être montré : présentation PowerPoint/PPTX, deck, slides, plaquette, brochure, catalogue, PDF client, document commercial, y compris « refais la présentation », « c'est fade », « que ça claque », « fais une folie ». Donne la chaîne obligatoire en phases (charte, propals, DA + pages témoins, lots, build, export regardé, passe folie) et les portes où l'utilisateur valide. Pas pour un écran d'appli ou une page de site (maquette-canevas, verif-ecran), ni pour un contenu réseaux (phase-da-contenu)."
---

# Document haut de gamme : la chaîne en phases

Un document raté coûte une refonte entière : rien ne part en lots sans validation, d'où les portes ci-dessous.

## Règles dures

1. **Le fil principal ne conçoit ni ne code le document.** Il appelle l'agent `doc-haut-de-gamme`, UNE phase par appel, et porte les validations de l'utilisateur entre deux appels.
2. **Porte témoins** : aucun lot tant que l'utilisateur n'a pas dit OK sur les pages témoins. La preuve est sa phrase citée (ou la ligne de `DERNIERE_VERSION.md`). Sans preuve : s'arrêter et rendre « porte non franchie ».
3. **Porte propals** : aucune DA ni page finale tant que sommaire + contenu ne sont pas validés par l'utilisateur.
4. **Phase `lots` : générateur de plus de ~30 lignes** (pptxgenjs, python-pptx, HTML/CSS de pages) = `executant-ui`, jamais le fil ni l'agent Opus, jamais `executant`. En `propals` et `da-et-temoins`, l'agent Opus écrit lui-même les couvertures et les pages témoins.
5. **Rien n'est « fait » sans export regardé** : PNG de chaque page ouverts et vus (skill `verif-ecran`), côte à côte avec la maquette, liste des écarts même vide.
6. Un retour de l'utilisateur qui change la structure = retour à la phase propals ; les validations suivantes tombent.
7. Outil : HTML (ou Artifact) puis export PDF par défaut ; PPTX seulement si le livrable demandé est un .pptx.
8. **Vérifier les cadrages d'images** avant de dire une page finie et avant d'envoyer un PDF (léger compris) : sujet entier, photos nettes, vu en PNG zoomés, jamais de mémoire (table du bas).

## Les phases

| Phase | Qui | Livrable | Porte de sortie |
|---|---|---|---|
| 0. charte | `chercheur-web` | couleurs hex, typo, logo, 3 documents de la marque ; « rien trouvé » dit | aucune |
| 1. `propals` | agent `doc-haut-de-gamme` | 2-3 sommaires + contenus réellement différents, 2-3 couvertures, en HTML + PNG regardés | **l'utilisateur choisit** |
| 2. `da-et-temoins` | agent `doc-haut-de-gamme` | DA écrite (`DA.md`), maquette, 3 pages témoins (couverture + 2 pages types) en PNG | **l'utilisateur dit OK** |
| 3. `lots` | agent `doc-haut-de-gamme` qui lance `executant-ui` | générateurs par lots de 5-8 pages, d'après le fichier témoin validé | build sans erreur |
| 4. build + export | même appel ou appel suivant | fichier final + PNG/PDF de toutes les pages, regardés | écarts listés, cadrages vérifiés |
| 5. passe folie | agent `doc-haut-de-gamme` | une idée en plus par section, proposée en PNG, jamais appliquée d'office | **l'utilisateur retient ou non** |

L'agent ne peut pas poser de pop-up : il rend la main à chaque porte, le fil envoie les PNG à l'utilisateur (`AskUserQuestion`), note le choix dans `SUIVI.md` / `DERNIERE_VERSION.md`, puis relance la phase suivante en citant la validation.

## Consigne à donner à l'agent (une phase)

Phase ; dossier du document ; brief et public ; charte (chemin du rapport `chercheur-web`) ; fichiers déjà validés ; **citation de l'OK de l'utilisateur** qui ouvre cette phase ; format de sortie voulu.

## Détail à lire à la demande

| Si la tâche touche | Lis |
|---|---|
| le détail de la chaîne, les propals, le choix HTML / Artifact / PDF | `~/.claude/docs/documents_haut_de_gamme.md` |
| la mécanique d'un .pptx (pptxgenjs, rendu en images) | skill `anthropic-skills:pptx`, chargé par `executant-ui` |
| la capture et la comparaison à la maquette | skill `verif-ecran` |
| le cadrage et la netteté des images (règle 8) | `~/.claude/skills/doc-haut-de-gamme/references/cadrages-images.md` |
