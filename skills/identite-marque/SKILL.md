---
name: identite-marque
description: "OBLIGATOIRE avant de CODER ou relire tout élément visible d'un site web ou d'une appli (page, écran, boutons, cartes, cadres, séparateurs, icônes, polices, couleurs, mise en page), et pour tirer le kit d'identité (règles communes) d'une piste déjà choisie ; aussi quand un rendu « fait IA », générique, sans personnalité. À appeler même pour annoncer un plan ou une liste de contrôles. Donne le contrôle à faire AVANT de coder un composant (kit validé par l'utilisateur, ou charte validée d'un produit en ligne, sinon on s'arrête) et la façon de tirer le kit. PAS pour un projet dont l'idée n'est pas encore trouvée (ideation d'abord), ni un contenu réseaux (phase-da-contenu), ni l'audit d'une charte existante, ni la mécanique du canevas (maquette-canevas)."
---

# Identité de marque (site ou appli)

Critère de réussite : en voyant l'écran on dit « ça, c'est <la marque> », pas « ça fait IA ». Une identité = des formes, une typo et des rappels cohérents PARTOUT, jusqu'aux petits détails (boutons, rainures, cadres) : ce sont eux qui trahissent le générique.

## Règles dures
1. **L'idée d'abord, le kit ensuite, puis le code.** L'idée se trouve avec `ideation` ; pas de piste choisie, ou pistes rejetées = y retourner, rien de codé. Le kit se tire de la maquette de la piste choisie : il fixe la cohérence, il ne cadre jamais la recherche. L'utilisateur valide TOUJOURS le kit (boutons, champs, couleurs, états) avant le code, même pour une seule page ; ensuite le code s'enchaîne seul. Exception : petite retouche d'un produit en ligne qui a sa charte ou son kit validé, pas de nouveau kit.
2. **Partir de ce qui est déjà identitaire** : le repérer, le garder tel quel, le décliner. Marque qui a déjà un site : le kit décrit d'abord ce qui est gardé. Ne jamais remplacer un élément que l'utilisateur a validé ; une charte validée prévaut.
3. **Aucune police, fonderie, marque ou studio cité de mémoire** : tout vient de `chercheur-web`, licence commerciale vérifiée et citée.
4. **Pas de défaut générique** : pas de police réflexe (Inter, Space Grotesk, Poppins) sans justification, pas de composant standard non dérivé du kit.
5. **Contrôle final** : chaque composant d'écran pointe vers un élément du kit ; tout composant « par défaut » est signalé dans le rapport, jamais passé sous silence.

Boutons et composants (forme, états, mouvement) : `kit-composants-marque` fait foi.

## Qui fait quoi
- Concevoir les pistes et le kit = Opus, jamais Sonnet ni le fil principal : marque ou logo = Opus seul (`<depot-pipeline>/outils/seul.py`) ; identité d'une application ou d'un site = `architecte`.
- `executant-ui` applique le kit validé, sans l'inventer. Pas de kit validé, même avec une maquette validée : il s'arrête et rend ce point (sauf l'exception de la règle 1).
- Un agent ne questionne pas l'utilisateur : il rend planches + recommandation, le fil principal envoie le pop-up.

## Quelle doc lire (à la demande)
Dossier : `~/.claude/skills/identite-marque/references/`
| La tâche touche | Lire |
|---|---|
| Passer de la piste choisie au kit : existant, état des lieux, variantes, choix | `methode.md` |
| Construire ou compléter le kit ; règles communes à tout le site | `kit-identite.md` |
| Un rendu « fait IA », relire une maquette, remplacer du générique | `signaux-ia.md` |
| Coder ou relire un écran d'après le kit, rapport de fin | `controle-final.md` |
