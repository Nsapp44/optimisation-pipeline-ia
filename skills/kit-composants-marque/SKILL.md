---
name: kit-composants-marque
description: "Skill UNIQUE pour PRODUIRE un kit de composants d'interface propre à une marque (design system, UI kit, planche specimen, moodboard de composants) : boutons complets (variantes, tailles, états), champs, badges, chips, cartes, navigation, e-commerce ; aussi pour « dé-IA-tiser » boutons ou navigation. Formes tirées de la piste choisie, dégrossissage en tours si la forme hésite, bons termes, recette d'un bouton. PAS pour trouver l'idée (ideation), ni fixer l'identité ou la barrière avant écran (identite-marque), ni l'audit d'une charte existante."
---

# Kit de composants de marque

But : des composants qu'on reconnaît logo masqué, surtout des **boutons complets**, chacun pensé seul. Il vient APRÈS le choix de la piste (`ideation`) : ces règles servent à finir et à rester cohérent, elles ne brident pas la recherche.

## Règles dures
1. **Partir de la piste choisie et de la marque** (maquette, logo, `DERNIERE_VERSION.md`). Chaque bouton a une histoire d'une ligne, chaque composant sa ligne « Dérivé de : … ».
2. **Garder tel quel ce que l'utilisateur a validé ou aimé**.
3. **L'utilisateur hésite sur une forme : dégrossir par tours**, toutes les pistes sur UNE planche (`methode.md`). Forme claire dans la maquette choisie : pas de tours, on la finit.
4. **Une grammaire de forme par élément** : tirée du logo, une seule coupe, même place, angles constants ; un ornement qui ne sert aucun état part (`forme-bouton.md`).
5. **Bouton complet** avant « fini » : variantes × tailles × 9 états montrés statiquement (`boutons.md`).
6. **Contrastes calculés par script** ; zone de clic cible 44 px (maison ; WCAG AA = 24 px).
7. **Mouvement** en `transform`/`opacity`, couleurs par propriétés nommées, jamais `transition: all`, reduced-motion.
8. **Geste filmé** avant de proposer une forme finie : pas de bande d'images = pas de proposition (`construction-finition.md` § g).
9. **Rien de mémoire** (police, marque, référence) : `chercheur-web`, licence vérifiée.
10. **Viser haut** : étudier de vrais boutons signature (cités sur la planche) ; entre plusieurs pistes, au moins une sort franchement du rectangle ; finition contrôlée avant de publier (`construction-finition.md` § f).
11. **Flèche = action, case = sélection** : la flèche (pastille + flèche) dit « je passe une étape / j'agis » ; un CHOIX (option, durée, type, qualité, filtre) est un sélecteur à case carrée cochée/vide (groupe segmenté, couleur de sélection distincte de l'action), jamais un bouton fléché. Cases de même hauteur, alignées en rangées propres à 375/768/1440 (`boutons.md` § 0 bis).
12. **`design-critique` une fois**, sur la planche finale, avant de la rendre.

## Qui fait quoi
- Concevoir = Opus, jamais le fil principal : application ou site = `architecte` ; marque ou logo = Opus seul (`<depot-pipeline>/outils/seul.py`). `executant-ui` (Sonnet) code d'après le kit validé par l'utilisateur, sans inventer de composant.
- Un agent ne questionne pas l'utilisateur : planches + recommandation + questions ; le fil principal envoie le pop-up.
- Même erreur 2-3 fois ou doute métier : s'arrêter, rendre le blocage.

## Quelle doc lire (à la demande)
Dossier : `~/.claude/skills/kit-composants-marque/references/`
| La tâche touche | Lire |
|---|---|
| Nommer un composant, un état, un pattern ; brief | `vocabulaire.md` |
| Démarrer : traits, jetons, tours si la forme hésite, marque validée | `methode.md` |
| Silhouette bouton/champ/carte, coupe, signature | `forme-bouton.md` |
| Tout bouton : gestes, états, libellés, icônes, recette | `boutons.md` |
| AVANT de coder un bouton : filet, durées, ressorts, toucher, amplitude, finition, geste filmé | `construction-finition.md` |
| En-tête, tiroir, onglets, filtres, pagination, pied | `navigation.md` |
| Rendu générique « fait IA » | `anti-ia.md` |
| Planche HTML, champs, icônes, séparateurs, captures, rapport | `livrable.md` |
| Sources des idées, licences | `sources.md` |
