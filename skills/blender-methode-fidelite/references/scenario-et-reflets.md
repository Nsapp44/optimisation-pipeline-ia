# Scénario d'abord, émetteurs, reflets

Quand la lire : avant de décider quoi modéliser en 3D (porte 0), avant de modéliser une lumière visible dans le concept (porte 2), et à chaque passe de mesure (reflets).

## 1. Scénario d'abord (porte 0)
- Avant de modéliser, lire le scénario et le trajet de la caméra : plans, images clés, où elle va, ce qu'elle voit de près.
- On modélise en 3D seulement là où la caméra va, et ce qu'elle voit de près.
- Tout ce qui est hors trajet devient des couches plates en parallaxe : décor extérieur vu par des vitres, intérieur d'un objet vu par un hublot, fond lointain.
- Une scène en couches = 2 à 4 plans à des profondeurs différentes, avec alpha.
- Les images viennent de GPT (skill `prompts-chatgpt-images`, un seul appel à la fois). Demander des couches séparées en alpha, jamais une plaque unique.
- Exemple vécu : la caméra avance jusqu'à la machine et ne sort jamais. La ville en ruine derrière les vitres = couches (épave proche, immeubles, ciel). L'intérieur du tambour = même principe.

## 2. Compter les émetteurs (porte 2)
- Avant de modéliser une lumière, compter les sources du concept. Un « double trait lumineux » peut être UN tube et son reflet dans une vitre.
- Garder le reflet, ne pas modéliser un deuxième tube.
- Vérifier par une requête bpy le nombre d'objets émissifs de la scène.
- Vérifier par une paire de rendus : vitre visible / vitre cachée. Si le second trait disparaît vitre cachée, c'est un reflet.

## 3. Reflets (à chaque passe)
- Comparer en paires de crops natifs les zones de reflet (vitre, sol, hublot) avec le concept, au même titre que les objets.
- Pas de « fait » sur une scène dont les reflets n'ont pas été regardés.

## 4. Niveau d'exigence
- Rouille, textures, lumières : on s'approche au mieux du concept, pas à l'identique.
- La géométrie, elle, se mesure (IoU, cibles chiffrées).
