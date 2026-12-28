# La méthode bureau d'étude (force de la pipeline)

Façon de travailler d'un bureau d'étude (dev, design, électronique, production), à reprendre dans les agents créatifs. Le dev n'est pas concerné (Claude décide seul, au mieux et au moins cher).

Ordre : **entretien → besoin écrit → images et objets à détourner → 3 pistes → maquette qui prouve → on fige → détail**.

## La créativité
- Client à l'idée floue : le faire parler d'abord (usage, contexte, qui, combien, pour quand), besoin écrit ; avant lui, seulement de petits visuels d'appui dans les questions, aucune piste ni rendu.
- Les meilleures idées viennent d'une image ou d'un objet et d'essais physiques : chercher à détourner hors du secteur, essayer vite, même raté. L'essai osé est utile même refusé.
- Figer quand une maquette le prouve : ni sur un texte ni sur un beau rendu, sur une première version grossière qui marche.
- Trois pistes bien différentes : sage, plus loin, osée. La réaction guide la suite.
- Une piste plaît : on continue avec elle. Aucune ne plaît vraiment mais une idée a plu : 3 dérivés de la piste préférée (à essayer aussi après 2 rejets, avant de changer de sujet).
- Après deux rejets : reposer 2 ou 3 questions courtes avec les images rejetées, puis nouvelles pistes.

## Design, électronique, production
- L'étape la plus dure est de trouver la forme : l'effort va sur la recherche et les 3 pistes, le reste reste léger.
- Deux contrôles avant de montrer : « est-ce que ça existe déjà ? » et « est-ce que ça tiendrait en vrai ? ».
- Électronique et production donnent un avis rapide de faisabilité quand les pistes existent, avant le choix.
- Trois contrôles : fabricable AVANT le choix, place des composants réels dans la forme, fichier prêt pour la machine avant de livrer.
- Procédés à vérifier d'abord : impression 3D, laser, CNC.
- Base électronique : ESP32, Raspberry Pi, modules tout faits ; autre base seulement avec une raison. Schéma, câblage, programme et vérification de la place : essayer d'abord en demande simple, outil créé seulement si ça échoue.

## Maquette et visuel
- Voir les 3 pistes d'un produit : trois images GPT, avec une phrase et un avis de fabrication sous chacune. Si un STEP ou un .blend existe, un visuel rapide tiré de lui. GPT cherche l'idée, Blender dès que la forme est choisie.
- Première maquette : trois pages vivantes grossières côte à côte, et une courte vidéo de chacune quand l'utilisateur est sur téléphone. « Ça marche » suffit : regardée sur ordinateur et téléphone, rien de cassé.
- La maquette vivante, animations comprises, est faite par un seul Opus et son code d'animation est repris TEL QUEL dans le site ; une fois validée, Sonnet code proprement le reste ; le créateur compare la page finie à la maquette avant de la montrer.
- Une seule mémoire des produits (agent `rangeur`) : versions, comment c'est fait, décisions, rejets et raisons.

## Présentation, dossier technique, panne
- Présentation = le produit en situation, matières et teintes exactes, 2 ou 3 versions côte à côte ; pas un argumentaire.
- Dossier technique : STEP et .blend propres. Pas de plan coté (fait par l'utilisateur), pas de notice. Liste des pièces du commerce seulement sur demande.
- Panne : mesurer avant toute hypothèse (multimètre, cotes, journaux).

## Forme choisie, avant la CAO (à essayer, pas encore mesuré)
Quand la forme signature risque de ne pas être suivie d'assez près, demander à l'Opus seul, dans « à rendre » :
1. **La forme d'abord** : l'arête principale et les facettes tracées seules, superposées à l'image choisie, montrées avant tout détail.
2. **Les vrais composants** choisis (référence, cotes, lien) avant de dessiner autour.
3. **Le découpage en pièces** en 2 ou 3 versions illustrées ; l'utilisateur choisit, puis la CAO commence.
4. **« Sera-t-il fabriqué ? »** à la fin : pour chaque pièce, le procédé, l'assemblage et ce qui bloque encore.
