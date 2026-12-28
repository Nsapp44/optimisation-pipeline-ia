# GIF et MP4 par GPT

Quand la lire : boucle animée, GIF, MP4 ou planche de poses à faire par GPT.

## Ce qui marche
- **GIF ou MP4 fabriqué par code** : Codex génère des images puis les assemble lui-même. Rendu : une suite d'images, pas un mouvement fluide, basse résolution.
- **La sortie GIF directe de l'outil d'image ne marche pas** (erreur 400 « GIF output is not enabled », revue le 03/12 en 0.170 ; en 0.177.4, `image_generation_animation` est toujours désactivée). Ne pas la demander.

| Test du 18/11 (animation en boucle) | 6.2-astra | 6.2-sol | 6.1-terra |
|---|---|---|---|
| GIF | oui : 8 images, 437 px, 320 ms, 81 s | oui : 8 images, 437 px, 170 ms, 121 s | non, rend une planche |
| MP4 | oui : H.264, 2 s, 8 i/s, 95 s | non testé | non testé |
| Planche 2x4 | non demandée | non demandée | oui, très cohérente, 67 s |

- Modèle : 6.3-astra (à retester sur le GIF), repli 6.2-astra.
- Le fichier sort à la RACINE du projet : le déplacer dans `ref\` (seule une variante du script le fait). Le PNG copié par le script n'est qu'une image intermédiaire. Fichier non écrit : `script-et-pannes.md`.

## Lancer
GPT doit écrire le fichier : dans `_codex\`, écrire une variante `appel_ecrit.ps1` (même script, avec `-s workspace-write`) et l'appeler comme `appel.ps1`, `-Modele gpt-6.3-astra` écrit.

## Consigne
- 8 images, boucle : dernière pose proche de la première. GIF dans un décor : fond = l'intérieur du décor (ex. une ouverture du décor).
- Montrer à l'utilisateur avant toute intégration (flipbook Blender seulement après son accord) ; pas de version 3D de l'animal ou du personnage à la place.

## Repli sûr
Planche de poses 4x2 par `appel.ps1 -Image`, découpe en PNG par Pillow, assemblage Pillow (GIF) ou ffmpeg (MP4). Transparence : fond uni puis retrait de la couleur ; pas de vraie transparence.

## Hors Codex (veille du 08/11, à revérifier)
- ChatGPT Images 2.6, sur le web : GIF en boucle depuis un prompt ou une photo, basse résolution. Pas de vidéo (Sora fermé).
- API payante, jamais testée par nous : `gpt-image-2.6-sunburst` / `-flare`, `output_format: "gif"`, `frame_count` 2 à 16, `frame_duration_ms`.
- Droits : sorties à l'utilisateur d'après des résumés ; relire openai.com/policies avant une publication commerciale.
