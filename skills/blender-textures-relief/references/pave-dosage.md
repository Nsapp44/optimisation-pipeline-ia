# Pavé de dosage : choisir une valeur de matière sur planche, pas à l'aveugle

Quand la lire : avant de régler un paramètre de matière (rugosité, coat, intensité de crasse...) d'un asset, ou quand l'utilisateur dit « métal pas métallique », « trop mat », « plat ». Méthode validée par l'utilisateur le 15/11/2026.

## Principe
Un seul paramètre varie, 3 valeurs, rendu local gratuit (une capture par éclairage). L'utilisateur choisit sur planche ; ensuite UN SEUL rendu complet. Évite les boucles « rendu complet, retouche, rendu complet ».

## Procédure (par asset et par matière)
1. Choisir le paramètre (ex. rugosité 0,15 / 0,25 / 0,35). Les autres restent figés.
2. Rendre 3 variantes de la même pièce (même cadrage), en vue Standard, exposition 0, dans DEUX éclairages : studio (monde à reflets + 2 lampes + bandes émissives étroites) ET lumière de scène (clé, fenêtre, néon aux mêmes valeurs que la scène).
3. Ajouter dans chaque image une bille chrome et une bille grise 18 % (étalons : le chrome montre ce que l'environnement offre à refléter, la grise donne l'exposition).
4. Planche : variantes côte à côte, plus le crop de la référence GPT du même objet, mêmes dimensions.
5. Mesurer par variante et par éclairage : p50, rapport p99/p50, max, % de pixels en hautes lumières. Les mettre en légende de la planche.
6. Pop-up `AskUserQuestion` à l'utilisateur (options = les 3 valeurs, recommandation en premier) avec la planche envoyée par SendUserFile.
7. Valeur choisie : l'écrire dans le script de l'asset, lancer UN rendu complet.

## Exemple de référence (anneau métallique)
Pavé de 3 tores et billes, rendu sous deux éclairages (studio et scène) puis assemblé en planche. Résultat : rugosité 0,25 choisie.

## Pièges
- Une matière ne brille que si l'environnement a quelque chose à refléter : sans bande ou lampe sur le rayon réfléchi, la rugosité ne change rien. Placer la source sur le rayon calculé (ray_cast + réflexion).
- Ne pas viser p95-p50 sur une petite zone (boîte de 8 px) : trop bruité, utiliser p99/p50 et % hautes lumières sur la pièce entière.
- Juger en vue Standard, pas en AgX/Filmic (qui écrase les hautes lumières).
