---
name: blender-planches-reference
description: "À utiliser AVANT de modéliser un décor ou un objet 3D dans Blender d'après une image de concept : préparer les planches de référence (plan de dessus, kit modulaire, planches d'objets multi-vues) avec GPT, écrire le texte de cotes, puis le blockout argile. Déclencheurs : planche, level design, plan de dessus, turnaround, vues orthographiques, kit modulaire, blockout."
---

# Planches de référence avant de modéliser dans Blender

Modélisation, matières, éclairage et assemblage = Opus seul (`<depot-pipeline>/outils/seul.py` ; `architecte` seulement en repli). Ce skill donne la méthode de préparation et de contrôle.

## 1. Quand l'utiliser
- Utiliser : un décor ou un objet important à construire d'après une image de concept.
- Avant de préparer des planches : lire le scénario ; hors trajet caméra = couches plates, pas de planche 3D (`~/.claude/skills/blender-methode-fidelite/references/scenario-et-reflets.md`).
- Ne pas utiliser : un objet simple déjà disponible en asset CC0. Pas de planche, on prend l'asset.

## 2. Les planches et leur ordre
1. Plan de dessus de la pièce : la disposition seulement.
2. Kit modulaire : les pièces répétées (murs, sol, plafond, ouvertures).
3. Une planche multi-vues par objet important : face, profil, dessus ou 3/4, détail.
4. Ambiance et éclairage : c'est le concept lui-même. Pas de planche à égaler plan par plan.

## 3. Règle des cotes
- Les cotes viennent d'un fichier écrit par nous : `ref/cotes.json`. Mètres, un seul repère, origine déclarée, dimensions [x,y,z] par objet, hauteur réelle.
- Jamais de cote lue sur une image générée. Les planches sont demandées SANS chiffres ni texte.
- Mettre un plan à l'échelle avec UNE seule cote connue (px par mètre).
- Conflit entre le plan et les cotes : le signaler, ne pas « améliorer ».

## 4. Prompt type d'une planche multi-vues
Modèle français à copier :
> Planche de référence de [objet]. Vues orthographiques alignées sur une seule rangée : face, profil, dessus, détail. Même échelle pour toutes les vues, même ligne de sol. Fond gris uni, lumière douce et plate, sans perspective, sans ombre portée, sans texte, sans chiffre, sans logo. L'objet est fidèle à l'image jointe.

Version anglaise courte :
> Reference sheet of [object]. Orthographic views in one row: front, side, top, detail. Same scale, same ground line. Plain grey background, flat soft light, no perspective, no drop shadow, no text, no numbers, no logo. Match the attached image.

- Joindre le crop natif de l'objet tiré du concept.
- Appel par le skill `codex-gpt` : modèle indiqué par ce skill (il fait foi). Un seul `codex exec` à la fois.
- Ensuite : `Get-Process node,codex`, arrêter par PID ce qui traîne.
- Sauvegarder le prompt et la planche approuvée dans `ref/`.

## 4 bis. Autres références à demander (GPT ou l'utilisateur)
- Règle : dès qu'il manque une référence qu'on ne sait pas produire soi-même, on la demande (GPT par `codex-gpt`, ou l'utilisateur) au lieu de l'inventer. Le noter dans la liste de la porte 0.
- Textures de face à plat (porte 3) : façade d'un objet, mur, porte, sol, vus de face, sans perspective, sans ombre, bords droits, cadrés plein cadre. Projetées sur les faces PLANES (projection depuis la vue ou UV d'un simple rectangle).
- Décalques : rouille, coulures, taches, affiches, étiquettes sur fond uni facile à détourer, posés en plans ou en mélange de matière.
- Vues d'objets isolés sous un autre angle quand le concept n'en montre qu'un côté.
- Pas de « UV map » demandée à GPT : il ne connaît pas notre dépliage, l'image ne tomberait pas sur les bonnes faces.

## 5. Contrôle de la planche avant usage
- Regarder la planche.
- Masquer tout titre avant de mesurer.
- Mesurer chaque vue par 2 repères (sommet et sol) pour vérifier la même échelle.
- Vue hors échelle : la recaler par ces repères, ou régénérer cette vue seule.
- Noter les réserves dans SUIVI.md.
- Une planche est un guide de formes et de matières, pas une source de cotes.

## 6. Du plan au blockout
- Volumes gris nommés, noms repris de `cotes.json`.
- Une zone à la fois. Après chaque zone : capture de dessus orthographique superposée au plan.
- Blockout verrouillé avant toute matière.
- Kit : pièces nommées, empreintes en multiples d'une unité (1 m). Placement par une liste de transformations (nom, position, rotation).

## 7. Vérification
- Objet : rendu orthographique au même cadrage que la planche. Comparer la silhouette (largeur par bandes de hauteur).
- Scène : boîtes projetées contre le concept, IoU par élément, cible 0,85.
- Objets posés : rien ne flotte de plus de 1 cm. Vue basse à 30 cm du sol.
- Matières : couleurs mesurées à points fixes.
- **Colonne réf obligatoire (21/11/2026)** : chaque planche et chaque JSON de mesure a une colonne « réf » (crop/valeur de la référence) à côté de « rendu » ; jamais comparer seulement à l'ancien rendu. Échelle de la réf mesurée sur une cote connue avant toute mesure en mm, sinon incertitude écrite dans le JSON.
- Boucle bornée (nombre d'essais fixé d'avance).
- Une bonne mesure ne suffit pas : on regarde toujours la paire de crops.

## 8. Limites connues
- GPT ne garantit pas la même échelle entre les vues.
- GPT invente la profondeur.
- Un plan généré a des libellés incohérents.
- GPT ne sort pas de maillage 3D.

## 9. Sources d'inspiration (méthode seulement, aucun code copié)
- apekshik/anyscene
- Blog de Sidharth Satapathy, « floor plan to 3D house »
- grapeot/gpt_3d_skill (licence non affichée)
- majidmanzarpour/blender-game-skills (MIT)
