# Mesures : verif_video.py (vidéo ou dossier de frames)

Quand la lire : avant de lancer ou de faire lancer les mesures (commande, options, sorties, alertes).

## 1. Mesures (agent `testeur`, Haiku, ne modifie rien)

```
python -I ^
  ~/.claude/skills/verif-visuelle-video/verif_video.py VIDEO.mp4 ^
  --out <scratchpad>\verif_<nom> [--voix voix.wav] [--plans "c0:1-45,cao:46-120,..."] [--dense 226-285]
```
~25 s pour 15 s de vidéo. Sorties : `rapport.json`, `planche_generale.jpg` (toutes les 0,5 s),
`planche_impression.jpg` (plage dense, une image sur 2), `planche_transitions.jpg` (bornes de plan ±2),
`plein_fNNN.jpg` (frame 1, milieu de chaque plan, dernière, frames les plus suspectes). Frames numérotées
à partir de 1 ; cadre bleu = zone sûre (140 px côtés, 220 haut, 480 bas) ; bord rouge = alerte mesurée.
Jamais de sortie dans le dossier des vidéos à publier ni dans le dossier des rendus Blender.
Plans par défaut (exemple) : c0 1-45, cao 46-120, zoom 121-165, c1 166-225, m1 226-285 (impression),
revelation 286-330, photo 331-405, boucle 406-450. Autre vidéo : passer `--plans`.

Le `testeur` rend : la sortie console du script (alertes regroupées) + chemins des planches.

**Dossier de frames (avant montage, sans les regarder)** : même commande avec un DOSSIER à la place de la
vidéo (`verif_video.py DOSSIER_FRAMES --out ...`, sous-dossiers = plans, numéro = fin du nom de fichier).
Alertes : `image_noire`, `saut_lum` (saut de luminosité entre frames d'un même plan), `taches_sombres`
(part non claire des tuiles qui bondit par rapport aux frames f±4..12 du plan : intérieur creux, faces
manquantes), `trou`. Sorties : `alertes.json`, `mesures.csv`, `courbes.png`, `planche_alertes.jpg` (rouge =
pixels suspects). Code retour 1 si alerte. Calé sur une vidéo à tuiles claires ; autre sujet :
vérifier d'abord qu'un rendu sain donne 0 alerte.
