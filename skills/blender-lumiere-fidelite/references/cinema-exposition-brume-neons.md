# Éclairage cinéma Blender 5 (Cycles)

Recettes reformulées. Sources (MIT sauf mention) : github.com/arjun988/blender-skills, github.com/EL4CTEO/blender-skills, github.com/MartinRapcan/blender-claude-skill, geturna.com/en/guides/volumetric-lighting-blender. « Non testé 5.0 » = vient d'une source, pas vérifié en 5.0.

## RÈGLE 1 : exposition mesurée
- Jamais d'exposition globale (Color Management) > ~1.3 pour compenser des lumières faibles : elle multiplie grain et bruit de volume (cause du bruit, du rose et du nuage laiteux). Monter les lumières, pas l'exposition.
- Toujours mesurer la luminosité moyenne après un rendu de contrôle (160 px, 8 samples) :
  lum = 0.2126 R + 0.7152 G + 0.0722 B (Rec.709), moyenne sur l'image AFFICHÉE.
- Cible de réglage : 0.2 nuit, 0.25 low-key/jour sombre. La fenêtre de VALIDATION nuit reste 0,08-0,25 (SKILL.md, controle_rendu.py --nuit) : même mesure (Rec.709 moyenne), la cible est le point visé dans la fenêtre.
- Boucle : ev += log2(cible/lum) * k, k entre 0.35 et 1 ; 3-4 itérations.
- Écart final > ±2 EV = problème structurel (lumières/matériaux), pas un réglage d'exposition.
- Grain multiplicatif (Map Range 0.97-1.03 sur la couleur) plutôt qu'additif (l'additif salit les noirs).
- Clés en interpolation CONSTANT, une par plan, pour piloter exposition / brume / lumières (pas de drivers sur frame).

## Cône volumétrique et brume
- Spot : angle 40°, blend 0.3, shadow_soft_size 0.05, 500-2500 W selon la distance.
- Brume : Principled Volume. Densité 0.01-0.05 (rayons visibles) jusqu'à 0.1-0.26 (très dense).
  Formule : Density = 3.912 / visibilité(m). Anisotropie 0.6-0.8.
- Contradiction relevée : le « 0.5-1 » de certains blogs donne un mur opaque. Ne pas l'utiliser.
- volume_bounces 0 (1 si trop sombre). Boîte de brume locale (cube + Principled Volume) plutôt que volume du monde.
- Blender 5 : null-scattering par défaut ; `scene.cycles.volume_biased = True` redonne l'ancien ray marching (non testé 5.0).
- Pas d'ombres de volume avec le mode biaisé ; désactiver Volume Scatter des lampes qui n'éclairent pas la brume.
- Rayons décoratifs : Glare Sun Beams en compositing (pas de vrai volume).
- Densité animée par plan (clés CONSTANT) si les plans serrés ne doivent pas changer d'aspect.

## Néons / fluos
- Néon : mesh tube en émission, strength 5-30 (partir de 15) + une area light faible (~10 W) pour le halo réel.
- Fluo de couloir : area 6500 K, 50 W, 1.2 x 0.1 m, tous les 3 m. Activer `use_temperature` sur la lampe.
- Teintes : tungstène 2700-3200 K, fluo 4000-6500 K, lune rendue 8000-9000 K.
- Flicker : ±30 % sur 1-2 lampes à la fois (jamais toutes), en salves puis creux brusques ; F-curve Noise ou keyframes aléatoires seedés (reproductible).

## Sols mouillés (wet = 0..1)
- Poreux : base color x (1 - 0.55 wet) ; roughness x (1 - 0.6 wet).
- Coat roughness 0.12 mouillé, 0.02 flaque ; IOR 1.33.
- Flaque : seuil de bruit 0.62 - 0.24 P (P = intensité de pluie/humidité).
- Reflet = point miroir de la source : placer les flaques dans les taches de lumière ; un tube au plafond hors champ ne se voit pas.
- Lumière rasante renforce les reflets.

## Bruit de volume
- 256+ samples, échantillonnage adaptatif, débruitage OIDN.
- Une grande source plutôt qu'une petite près d'un volume dense.
- Option : brume dans un view layer séparé, recomposée en compositing.

## Pièges Blender 5.x
- Moteur EEVEE = 'BLENDER_EEVEE' (pas 'BLENDER_EEVEE_NEXT').
- Compositing : `scene.compositing_node_group` (plus `scene.node_tree`).
- Nœud Glare : les réglages sont des sockets d'entrée, plus des propriétés du nœud.

## Cadrage
- Contrôler en coordonnées écran (NDC, via world_to_camera_view) que les éléments clés restent entre 0.05 et 0.95.
