---
name: verif-visuelle-video
description: "Contrôler une vidéo d'un compte réseau ou d'une application (format selon la charte du compte ; outil calé sur 1080x1920) avant de la montrer à l'utilisateur : mesures et contrôle à l'œil après chaque rendu ou montage ; à utiliser pour « vérifie la vidéo », « contrôle le rendu », « avant envoi »."
---

# Vérification visuelle d'une vidéo avant livraison

But : que l'utilisateur ne découvre plus lui-même les bugs (halo orange, impression incohérente, textes coupés...).

## Déroulé (toujours dans cet ordre)

1. **Mesures** : agent `testeur` (Haiku, ne modifie rien) lance `verif_video.py` sur la vidéo ou sur un dossier de frames ; il rend la sortie console + les chemins des planches.
2. **Contrôle à l'oeil** : fil principal, ou `lecteur` si > 3 images ; les 18 points, contre la charte du compte.
3. **Le fil principal tranche** (section 3) et rend le rapport (section 4).

Jamais de sortie dans le dossier des vidéos à publier ni dans le dossier des rendus Blender.

## Références (à lire avec Read, seulement quand l'étape arrive)

| Étape | Fichier | Quand la lire |
|-------|---------|---------------|
| 1. Mesures | `~/.claude/skills/verif-visuelle-video/references/mesures.md` | avant de lancer ou de faire lancer les mesures : commande, options `--plans`/`--dense`/`--voix`, sorties, plans par défaut, mode dossier de frames et ses alertes |
| 2. Contrôle à l'oeil | `~/.claude/skills/verif-visuelle-video/references/controle-oeil.md` | au moment de regarder les planches : table des 18 points (mesure associée à chacun), palette/format selon la charte du compte, limites du script hors du compte d'origine |

## 3. Ce que tranche le fil principal

- Gravité : **majeur** = visible en lecture normale sur téléphone (halo, brûlé, saut d'impression,
  texte coupé, flash, son hors plage) ; **mineur** = visible seulement image par image.
- **Pas d'envoi à l'utilisateur tant qu'un KO majeur reste.** On corrige (Blender/modélisation = Opus seul
  lancé par le fil principal), on refait le rendu, on relance ce skill.
- Les mineurs sont listés dans le message à l'utilisateur, jamais tus.

## 4. Format du rapport

| # | Point | OK/KO | Gravité | Frames | Preuve (planche/plein + mesure) |
|---|-------|-------|---------|--------|---------------------------------|

Puis : verdict (« livrable » / « à corriger »), liste des corrections proposées, chemin des planches.
