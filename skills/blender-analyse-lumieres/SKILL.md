---
name: blender-analyse-lumieres
description: "Avant de placer ou régler la moindre lampe en 3D d'après une image concept Blender : ANALYSER d'où vient chaque lumière du concept (inventaire des sources : vitres/extérieur, luminaires, néons, écrans LCD, reflets), puis PLACER seulement ces sources et AJUSTER par mesure de luminance rendu/concept. À appeler pour toute scène refaite d'après un concept dès qu'on parle d'éclairage, d'ambiance fausse (trop de lumière en haut, luminaire éteint, machines brûlées, sol qui ne brille pas, teinte verte ou orange trop forte, aplat orange inexpliqué). Complète blender-lumiere-fidelite (réglage EV, seuils, dosage des émetteurs). Modélisation/éclairage = Opus seul (<depot-pipeline>/outils/seul.py) ; les agents Sonnet de rendu/vidéo n'analysent ni ne placent les lumières."
---

# Analyse des lumières du concept, puis placement et ajustement

Complète `blender-lumiere-fidelite` (porte 2 : seuils, exposition, émetteurs) sans le dupliquer : ici, le QUOI et le OÙ des sources.

## Règles dures
1. **Ordre** : assets placés en scène NEUTRE d'abord ; lumières dans une passe dédiée AVANT le rendu final ; puis passe d'ajustement (comparaison au concept). Jamais de lampes pendant la modélisation.
2. **Inventaire d'abord** : pour chaque zone claire du concept, nommer la source physique (extérieur par vitres, luminaire, néon, écran LCD, reflet). N'allumer QUE ces sources. Interdit d'ajouter une light là où le concept n'en a pas (symptôme : ambiance fausse en haut). Tableau « source -> où dans le concept -> puissance -> effet » écrit avant tout placement.
3. **Luminaire visible dans le concept = allumé s'il l'est dans le concept** : l'émetteur existe, est actif (force > 0, visible au rendu) et éclaire.
4. **Puissance** : médiane de luminance par zone, rendu / concept, cible rapport 0,8-1,25. Sources grandes, douces, éloignées plutôt que petites et fortes (trop fort = machines brûlées). Jamais compenser par l'exposition.
5. **Sol brillant/mouillé** : rugosité basse + extérieur par les vitres (règle 10) ; vérifier le damier brillant comme dans le concept.
6. **Teinte trop forte** (ex. vert) : baisser l'intensité de CETTE source, pas la teinte globale.
7. **Élément lumineux ou orange inexpliqué** (ex. gros aplat orange sur vitre) : dire ce que c'est dans le concept ET dans le rendu avant de corriger.
8. **Source visible (tube néon, luminaire, écran) = l'OBJET devient émetteur** (Emission sur son matériau, + lumière interne si besoin). Jamais une light rajoutée à côté, jamais un anneau. **Tube néon** : Mix Shader de 2 Emission + Light Path « Is Camera Ray » (couleur vue caméra / puissance scène), sinon il blanchit.
9. **Anneaux/halos du concept** : les observer autour de chaque source pour doser la puissance ; trop fort = source brûlée (cœur blanc, halo plus large que le concept).
10. **Extérieur nocturne très tamisé** par les vitres (faible, doux, grande source) : il fait briller le sol.
11. Un seul changement de source par rendu de contrôle ; rapport = tableau avant -> après par zone.

## Si la tâche touche X, lis d'abord
| Tâche | Fichier |
|---|---|
| Inventaire des sources (méthode, modèle de tableau) | `~/.claude/skills/blender-analyse-lumieres/references/inventaire-sources.md` |
| Placer puis ajuster (passes, luminance par zone, script de mesure, sol, teintes, aplat inexpliqué) | `~/.claude/skills/blender-analyse-lumieres/references/placement-ajustement.md` |
| Source visible = objet émetteur, halos, extérieur nocturne tamisé | `~/.claude/skills/blender-analyse-lumieres/references/emetteurs-halos-exterieur.md` |
| Sources externes : lecture d'image, calibration, mesure, recette néon, licences | `~/.claude/skills/blender-analyse-lumieres/references/sources-externes.md` |
| Méthode zéro puis une source, carte du résidu teinté, leçons chiffrées, pièges area retournée / driver / visible_shadow | `~/.claude/skills/blender-analyse-lumieres/references/zero-puis-une-source.md` |
| Seuils de contrôle, dosage d'un néon/tube, exposition, brume | skill `blender-lumiere-fidelite` |
