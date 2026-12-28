---
name: veille-existant
description: "À appeler DÈS que l'utilisateur annonce un projet à faire avec des contraintes (« j'ai un projet », « il faut sourcer / trouver ce qui existe », pièces du commerce, roues, moteurs, capteurs, fichiers STEP, licence, acheter ou fabriquer, « propose-moi large »), tous projets confondus. Veille LARGE de l'existant par sous-fonction, tableau de pistes (y compris folles), matrice options x contraintes recalculable, décision en pop-up. AVANT de proposer ou de concevoir."
---

# Veille de l'existant (idéation large, puis tri par contraintes)

L'utilisateur veut des propositions TRÈS LARGES, jamais 2-3 trucs. On cherche tout ce qui existe et tout ce qu'on peut faire, PUIS on tranche selon ses contraintes (il en ajoute, en retire, « finalement on peut utiliser ça »).

## Règles dures
1. Reformule le projet et chaque contrainte en UNE ligne. Liste les **sous-fonctions** à sourcer (ex. entraîner, alimenter, percevoir, fixer), y compris celles qu'il n'a pas citées.
2. Veille avant toute proposition. Le fil principal découpe en sous-fonctions, lance des `chercheur-web` EN PARALLÈLE (un appel = UNE sous-fonction ; consigne « mode veille » : `references/lots-et-sources.md`), écrit leurs tableaux dans le dossier de veille, fait lui-même le cadrage et le tri, ouvre le pop-up et tient le SUIVI. `chercheur-web` n'a ni lecture ni écriture de fichiers : tout ce qu'il doit savoir est dans la consigne, et son message final est le tableau. 5 à 8 recherches par lot, davantage seulement si ça ne converge pas. Le fil principal ne fait pas de recherche web lui-même.
3. Rendu : tableau large par sous-fonction, 5-8 pistes minimum quand elles existent, folles/hors contraintes incluses mais marquées comme telles. Chercher aussi les APPROCHES alternatives (fabriquer, détourner, autre principe), pas seulement des produits.
4. Matrice options x contraintes ; quand l'utilisateur change les contraintes, recalcule SANS refaire la recherche. Garde les écartées et la raison.
5. Décision : pop-up `AskUserQuestion`, recommandation en premier. Décision + écartées vont dans le SUIVI du chantier (nomenclature acheté / fabriqué).
6. Interdits : s'arrêter à 2-3 résultats ; inventer une référence, une cote ou un prix ; copier sans vérifier la licence ; cacher un « rien de probant » (le dire en une ligne avec le nombre de recherches). Page bloquée (403/429) = **NON VÉRIFIÉ**, jamais déduit.

## Lire selon la tâche
| Si la tâche touche… | Lis (chemin absolu) |
|---|---|
| Cadrage (bête à cornes, fonctions), consigne « mode veille » aux `chercheur-web` : lots, sources (GitHub, GitLab, PyPI/npm, boutiques, CAO, annuaires de skills), formulation | `~/.claude/skills/veille-existant/references/lots-et-sources.md` |
| Colonnes du tableau d'options, marquage folle / NON VÉRIFIÉ, licences | `~/.claude/skills/veille-existant/references/tableau-options.md` |
| Matrice options x contraintes, recalcul, options écartées, pop-up, SUIVI | `~/.claude/skills/veille-existant/references/matrice-et-decision.md` |

## Frontière avec l'existant
- `ideation` : intention FLOUE et visuelle (motif, logo, ambiance), 2-3 pistes à regarder. Ici : projet avec contraintes, inventaire exhaustif de l'existant.
- Synthèse de retours d'utilisateurs : pas ici. Ici : sourcer produits, fichiers, méthodes.
- Modélisation = Opus seul lancé par le fil principal (`<depot-pipeline>/outils/seul.py`) pour Blender, `architecte` pour la CAO ; les agents Sonnet de veille ne modélisent pas.
