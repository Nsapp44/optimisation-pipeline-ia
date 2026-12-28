# Recette de matière (BROUILLON, non prouvée) : métal, émail, rouille

Quand la lire : avant de définir les matières d'un asset métallique ou peint (machine, anneau, charnière). Statut : brouillon issu d'un essai du 15/11/2026, à confirmer par les pavés (`pave-dosage.md`) avant de la tenir pour acquise.

## Règles retenues
- Metallic binaire : métal nu = 1, émail/peinture = 0 + vernis (Coat), rouille = 0. Jamais 0,6 ou 0,8.
- Une matière ne brille que si l'environnement a quelque chose à refléter : monde studio gris uni = métal et verre éteints. Prévoir des bandes émissives étroites (invisibles caméra) posées sur le rayon réfléchi.
- Juger en vue Standard. Ne pas viser p95-p50 sur une boîte de 8 px.
- Rugosité jamais constante : bruit environ 0,75-1,25 + crasse.

## Valeurs essayées
| Matière | Base | Rugosité | Autre |
|---|---|---|---|
| Émail peint | #C5C1AD x0,85 / usé #969889 | 0,32 x bruit + 0,30 x crasse | Coat 0-0,55 (0 sur rouille/crasse), Coat rug. 0,10-0,35 |
| Rouille | #1E150F / #4A2C1B / vif #8C4B25 (rare) | 0,70-0,95 | bump 0,45 / 1,2 mm |
| Coulure | brun moyen | rugosité x0,55 (film lisse) | pas de vernis |
| Inox / acier | #747D76, metallic 1 | 0,25 à 0,34 (0,25 choisi sur pavé anneau) | arêtes polies 0,12, x1,6 plus claires |
| Caoutchouc, plastiques | couleur mesurée | x(0,75-1,25), 0,9 sous poussière | poussière faces hautes + creux, bump 0,25 |
| Écran fumé | #111A19 | 0,15 | reflet net, pas voile |

