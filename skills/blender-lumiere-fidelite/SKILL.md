---
name: blender-lumiere-fidelite
description: "Porte 2 de la refonte d'une image en 3D Blender : régler la LUMIÈRE d'une scène en rendu argile pour qu'elle ressemble au concept (répartition claire/sombre, nuit 0,08-0,25, rendu fade, noir, brûlé ou plat ; SUREXPOSITION / dosage d'un néon, tube ou enseigne), faire suivre les lumières des objets déplacés, et contrôler chaque rendu avec controle_rendu.py. À appeler dès qu'une scène Blender refaite d'après une image paraît plate, trop sombre, trop claire ou ne ressemble pas au concept. Contient aussi l'éclairage cinéma (exposition mesurée en boucle, brume/cône volumétrique, néons/fluos, flicker, sols mouillés, bruit de volume, pièges Blender 5) : skill unique pour toute la lumière (fusion du 18/11/2026)."
---

# Lumière de fidélité (porte 2)

S'ouvre seulement quand la géométrie est mesurée (porte 1, `blender-modelisation-bpy`). Chapeau : `blender-methode-fidelite`. Modélisation et éclairage = Opus seul (`<depot-pipeline>/outils/seul.py`) ; les agents Sonnet de rendu/vidéo ne règlent pas la lumière.

## Règles dures
- **Règle Opus (13/11/2026)** : modélisation, textures, éclairage et assemblage de scène 3D = Opus seul (`architecte` en repli), jamais `executant` Sonnet. Sonnet : colle < 30 lignes, rendus via `testeur`, relecture. Boucles rendre → comparer au concept → relancer sur les écarts.
- Une seule mesure : luminance Rec.709 moyenne de l'image AFFICHÉE. Nuit = fenêtre 0,08-0,25, cible de réglage 0,2 ; jamais d'exposition globale > ~1,3 (monter les lumières). Écart > ±2 EV = problème structurel de lumières/matières.
- Rendu ARGILE d'abord : matériau gris unique, comparer au concept passé en gris (zones claires, rapport haut/bas, direction et dureté des ombres). Une source à la fois.
- On corrige les sources (position, taille, puissance, couleur) ; JAMAIS par l'exposition globale, un gain post ou une lampe d'appoint qui masque une lampe mal placée.
- Les lumières liées à un objet déplacé le suivent (halo de néon, reflet, appoint, cône de brume, lueur) : les lister à chaque passe de porte 1 et les déplacer ici.
- Nuit : moyenne de luminance entre 0,08 et 0,25 ; la nuit n'est pas une teinte bleue (contraste, flaques chaudes, silhouettes sombres, saturation réduite). Dehors sombre mais jamais noir.
- Seuils d'échec (`controle_rendu.py`) : moyenne < 0,05 = NOIR ; plus de 5 % de pixels > 0,98 = BRULE ; écart-type < 0,02 = PLAT ; avec `--nuit` hors 0,08-0,25 = HORS_NUIT.
- Contrôle de rendu après CHAQUE rendu de contrôle, avant de juger au crop. Plans protégés : lire la règle du SUIVI (la protection tombe à la fin de la porte 1).
- Émetteur visible (néon, tube, enseigne) : mesurer référence ET rendu avant de régler, doser force et rayon (jamais l'exposition), partir SOUS la référence ; % de brûlés > référence = passe refusée. Détail : `references/dosage-emetteurs.md`.
- « Fait » = mesure dans la cible + paire de crops natifs. Une passe qui dégrade un plan bon est annulée.

## Commande exacte du contrôle
Script de contrôle non fourni dans ce dépôt.
Sortie NOIR / BRULE / PLAT / HORS_NUIT / OK ; code 1 si au moins une image n'est pas OK. Détail et limites : `references/controle-rendu.md`.

## Si la tâche touche X, lis d'abord
| Tâche | Fichier |
|---|---|
| Liste de règles de lumière (clé/remplissage, températures, néons, brume, AgX, glare, light linking, Cycles) | `~/.claude/skills/blender-methode-fidelite/references/lumiere.md` |
| Contrôle de rendu, seuils, plans nuit, lumières à suivre | `~/.claude/skills/blender-lumiere-fidelite/references/controle-rendu.md` |
| Avant de régler un néon / tube / enseigne / émetteur visible, ou rendu qui surexpose les sources (trait épais, cœur blanc, brûlés) : mesurer ref vs rendu, doser force et rayon, pas l'exposition | `~/.claude/skills/blender-lumiere-fidelite/references/dosage-emetteurs.md` |
| Exposition mesurée (boucle EV, cible 0,2 nuit / 0,25 low-key), brume et cône volumétrique, néons/fluos, flicker, sols mouillés, bruit de volume, pièges Blender 5, cadrage NDC | `~/.claude/skills/blender-lumiere-fidelite/references/cinema-exposition-brume-neons.md` |
| Analyser d'où vient chaque lumière du concept, placer puis ajuster (inventaire des sources) | skill `blender-analyse-lumieres` |
| Lightmap / AO cuite (web, temps réel) | skill `blender-baking` |
