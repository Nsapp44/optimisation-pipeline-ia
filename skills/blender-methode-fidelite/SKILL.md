---
name: blender-methode-fidelite
description: "À utiliser dès qu'on doit REFAIRE une image (concept, photo, rendu GPT) en scène 3D Blender fidèle élément par élément, en peu de passes : ordre des portes (références en main, white box + caméra, lumière en argile, matières), tableau de mesure de départ, définition de « fait », retour arrière, interdit de compensation. Docs lumière et matières dans references/. Déclencheurs : refaire un asset usé (tôle rouillée, machine à laver) de zéro d’après un concept ou une photo, refaire cette image en 3D, fidélité au concept, recalage, passe mNN, IoU par élément, white box, la scène ne ressemble pas."
---

# Refaire une image en 3D dans Blender : méthode de fidélité

v3 (14/11/2026), SKILL court + docs de référence.
Modélisation, matières, éclairage, assemblage = Opus seul d'abord, lancé par le fil principal : `python -B <depot-pipeline>/outils/seul.py --modele opus --dossier <dossier> --demande <demande.md>`, demande d'après `<depot-pipeline>/docs/demande_type_opus_seul.md` (il n'a que les skills passés par `--skills` ; liste 3D conseillée dans ce modèle de demande). S'il bloque sur la fidélité : cette méthode, par `architecte` (lui nommer les skills Blender utiles) ; rendus et mesures = `testeur` ; le fil principal tient les portes, regarde les crops, tranche.

**ASSET USÉ À REFAIRE SEUL (tôle rouillée, machine, hublot...) : lis D'ABORD `~/.claude/skills/blender-methode-fidelite/references/asset-use-de-zero.md`** (recette 3-5 passes : géométrie complète avec `details_bpy`, CARTES tirées de la référence avec `cartes_usure`, matières avec `matieres_usure`, critère d'arrêt). Tout procédural sans cartes = interdit pour une tôle rouillée.
Skills voisins, à ne pas recopier : `blender-planches-reference` (porte 0), `blender-lumiere-fidelite` (porte 2, inclut l'éclairage cinéma), `verif-visuelle-video` (contrôle des images).

**RÈGLE DURE (15/11/2026)** : scène fidèle = ~40 % lumière, ~40 % matériaux, ~10 % placement, ~10 % modélisation ; matières JAMAIS à l'aveugle (curseurs, fiches) : références réelles + planche GPT + masque unique + triptyque concept | réel | rendu avant l'objet entier ; 2 passes sans gain = améliorer le skill, repartir de zéro (max 5). Procédure : `~/.claude/skills/blender-textures-relief/references/matiere-fidele.md`.

## Si la tâche touche X, lis d'abord
Ces docs ne sont pas préchargées : les lire avec Read avant de toucher au sujet.

| Tâche | Fichier |
|---|---|
| Lumière, porte 2, rendu fade, noir ou brûlé | `~/.claude/skills/blender-methode-fidelite/references/lumiere.md` |
| Matières, textures, relief, porte 3 | `~/.claude/skills/blender-methode-fidelite/references/matieres.md` |
| Portes 0 et 1, mesure IoU, pièges de mesure, leçons m27, conduite des rendus | `~/.claude/skills/blender-methode-fidelite/references/geometrie.md` |

| Régler une valeur de matière (pavé de dosage, planche, choix de l'utilisateur) | `~/.claude/skills/blender-textures-relief/references/pave-dosage.md` |
| **Asset usé refait de zéro seul** : recette, passes, critère d'arrêt, modules | `~/.claude/skills/blender-methode-fidelite/references/asset-use-de-zero.md` |
| Travail seul : réponses par défaut, limites connues des 3 modules | `~/.claude/skills/blender-methode-fidelite/references/solo-defauts-et-limites.md` |
| Valeurs d'un asset usé (exemple, à remesurer) | `~/.claude/skills/blender-methode-fidelite/references/valeurs-machine-exemple.md` |
| Quoi modéliser en 3D ou en couches plates, compter les émetteurs, reflets | `~/.claude/skills/blender-methode-fidelite/references/scenario-et-reflets.md` |

## Principe
Approche level design : toutes les références en main, puis assets et placements en white box, puis l'environnement, puis la lumière, puis les matières. Une porte ne s'ouvre que si la précédente est mesurée. Régler la lumière ou les matières sur une géométrie fausse ne fait rien gagner (7 passes perdues ainsi).

## Les portes
- **Scénario d'abord** : lire le scénario et le trajet caméra avant de modéliser ; 3D seulement là où la caméra va, le hors-trajet en couches plates alpha (GPT). Compter les émetteurs avant une lumière (trait double = tube + reflet). Reflets (vitre, sol, hublot) comparés en crops à chaque passe. Rouille, textures, lumières : au mieux du concept ; la géométrie se mesure. Détail : scenario-et-reflets.md.
- **Porte 0** : tout en main avant de construire (concept natif, `concept_elements.json`, `cotes.json`, planches, assets CC0). Détail : geometrie.md.
- **Porte 1** : caméra calée en premier, white box, tableau de référence AVANT toute correction, une passe = les 3 pires éléments, cible IoU ≥ 0,85. Détail : geometrie.md.
- **Porte 2** : lumière en rendu argile, matériau gris unique, comparer au concept en gris, une source à la fois. Détail : lumiere.md.
- **Porte 3** : matières et saleté, crops natifs par paires, couleurs mesurées à points fixes, saleté là où elle se forme. Détail : matieres.md.

## Règles valables à toutes les portes
- **« Fait »** = mesure dans la cible ET paire de crops natifs regardée. Sinon écrire « essayé ».
- **Une bonne mesure ne suffit pas** : un objet bien placé peut être caché derrière un autre. On regarde toujours le crop.
- **Interdit de compenser** : pas d'exposition par plan, pas de gain en post-traitement, pas de lampe d'appoint pour masquer une lampe mal placée. On corrige la cause. Une cible qui est un de nos anciens rendus pousse à compenser : le signaler à l'utilisateur.
- **Retour arrière** : sauvegarde `*_avant_mNN.py` avant chaque passe. Une passe qui dégrade un élément déjà bon est annulée, élément par élément (on garde ce qui a gagné).
- **Changer de levier** : 2 passes sans progrès sur un élément = autre approche (asset importé, planche GPT, remodélisation), jamais une 3e passe identique, jamais s'arrêter.
- **Pas de note sur 10, pas de jugement global à basse résolution** : crops natifs par paires + tableau.
- L'écart de couleur global (dE) est un témoin, pas une cible.
- Corrections par surcharges dans une fonction `mNN()` nommée, pour pouvoir annuler une passe sans toucher aux autres.

## Rapport de passe (ce que rend celui qui modélise)
Tableau avant → après par élément, éléments gardés / annulés, chemins absolus des rendus et du tableau, luminance des plans protégés, ce qui reste le pire. Pas de « fait » sans les deux preuves.

## Source
Méthode IoU par élément inspirée de majidmanzarpour/blender-game-skills (MIT), aucun code copié.

## Un asset à la fois (16/11)
Avant de modéliser un asset : se demander ce que c'est (fonction, sous-pièces), regarder de vrais exemples, zoom GPT de référence, itérer en studio isolé, scène finale à la fin. **Règle dure (19/11/2026) : on retravaille TOUJOURS l'asset lui-même, isolé (asset_studio.py / script de l'asset), jamais dans la scène principale ; la scène se met à jour depuis l'asset. Ne pas refaire une scène à chaque essai.** Détail et pièges : `references/pipeline-asset-isole.md`.

## Règles d'audit m43-m46 (21/11/2026)
Mesure qui sépare avant/réf (sinon changer de métrique) ; porte 3 = crops natifs + liste des écarts, une ligne par passe ; colonne réf toujours ; échelle mesurée sur une cote connue ; mot de l'utilisateur sans pixel = pop-up crops annotés ; pavé de dosage seulement sans biais fixe plus gros ; vérif de câblage sans rendu (<30 s) avant tout lot ; le jugement visuel de l'utilisateur prime. Détail : `references/pipeline-asset-isole.md`.
