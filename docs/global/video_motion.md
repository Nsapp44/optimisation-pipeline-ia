# video_motion.md — Sorti du CLAUDE.md le 24/10/2026

Sorti du CLAUDE.md le 24/10/2026.

## Vidéo / motion (décidé 22/10/2026)

- **Motion, animation, rendu vidéo (Blender, scripts de caméra, textes animés) = Opus**, pas Sonnet. Sonnet peut faire la colle et l'organisation, mais la conception et le rendu passent par un Opus seul (`<depot-pipeline>/outils/seul.py`, lancé par le fil principal), `architecte` en repli ; les images sont vérifiées avant « fini » ; même en session Opus, le fil principal ne les fait pas lui-même (28/12/2026). **Pas besoin d'une conversation Opus ni d'ultracode** : ultracode = problème extrêmement complexe ou architecture d'un nouveau projet seulement (CLAUDE.md). Pour les vidéos de présentation d'applis (gameplay + voix + sous-titres, petits effets motion), pas de Blender ni décors, Sonnet medium suffit.
- **Modélisation (3D/CAO, scènes Blender, correction de modèles ou de scènes) = TOUJOURS Opus, jamais Sonnet** (décidé 23/10/2026 après des bugs sur une vidéo). Sonnet ne modélise ni ne corrige une modélisation : il passe la main à un Opus seul (`<depot-pipeline>/outils/seul.py`, lancé par le fil principal) pour Blender, `architecte` pour la CAO (Opus, pas d'ultracode).

