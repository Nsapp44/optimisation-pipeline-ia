# Phase DA : méthode détaillée (24-25/11/2026)

Quand la lire : au lancement d'une phase DA, avant de maquetter.

## 1. Cadrage
- Entretien d'abord (skill `ideation`) ; ne pas reposer ce qu'il a déjà dit.
- Intention de l'utilisateur en 1 ligne (pas de reformulation vague : sujet, émotion visée, public).
- Charte du compte (résolution, durée max, palette) ; pas de secousse, pas de flash, pas de zoom gratuit (tout mouvement a une raison).
- Lire le SUIVI du chantier et les épisodes déjà validés pour ne pas contredire la série existante.

## 2. Références (agent `chercheur-web`)
- Consigne : recherche courte et ciblée sur ce que l'entretien a fait ressortir (l'écrire dans la consigne : par défaut l'agent en fait 15), références pro (motion design, vidéos explicatives/histoires qui donnent envie, FR et EN), liens.
- Rendu attendu : tableau « référence / ce qu'elle fait bien / on reprend ou pas / pourquoi ». Rien de probant = le dire, ne pas inventer de référence.

## 3. Pistes et maquettes
- 2-3 pistes vraiment différentes (ex. : A dossier d'enquête/collage, B typo géante + objet héros, C plan technique sur l'établi). Une même idée déclinée en 3 couleurs n'est pas 3 pistes.
- Chaque piste = une page HTML/CSS statique avec 3-4 plans clés au format du compte (`#p1..#p4` ; ex. 1080x1920), vraies photos et sources, détourage rembg si besoin. Un `commun.css` partagé pour la charte.
- Capturer les stills puis assembler une planche par piste.

## 4. Relecture critique avant de montrer (chaque planche)
- Lisibilité (texte lisible à taille téléphone, contraste sur le fond de la charte du compte).
- Aucun nom écrit sous un visage dont l'identité n'est pas attestée par une source.
- Rien de tronqué (texte, objet, bords de cadre) ; zone de sécurité de la plateforme respectée (charte du compte ).
- Charte respectée (couleurs, pas de flash). Corriger puis seulement montrer.

## 5. Choix
- Envoyer les planches avec SendUserFile, puis un pop-up `AskUserQuestion` : 2-3 options, recommandation en premier avec sa raison.

## 6. Mouvement
- Après le choix : UN plan animé de 3-5 s (moteur hybride) pour valider le mouvement, et lui seul.

## 7. Passage en production
- Validé = DA figée (noter dans SUIVI : piste choisie, charte, fichiers sources, plan animé validé). Production des épisodes : fil principal en Sonnet avec les skills vidéo (`executant-ui` pour une page). Pas de retour à la phase DA sauf changement majeur demandé par l'utilisateur.
