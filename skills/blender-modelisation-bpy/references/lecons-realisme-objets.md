# Leçons (06/12/2026) : rendu réaliste d'objets de rayon

1. Photos GPT AVANT de modéliser (face, 3/4, détail matière), montrées à l'utilisateur. Quota GPT épuisé : le dire, ne rien inventer.
2. Un asset = un .blend + studio + agent ; jugé À L'ŒIL contre SA photo (paire rendu|photo). Les chiffres seuls ont laissé passer « papier ».
3. Un gros assemblage (rayonnage de 232 instances) épuise 4 itérations : découper en sous-assets (sachet, bouteille, carton, meuble, tête), l'assemblage ne fait qu'instancier.
4. Film plastique : relief réel (sommets déplacés + bump), jamais Voronoi constant par cellule sur maillage grossier ; pas de gris mélangé dans Base Color ; Coat Normal câblé.
5. Délavé : tester rendu diffus seul (coat 0, spéculaire 0) AVANT de toucher aux matières ; S < 0,6 = vue AgX ou voile des sources larges.
6. Bouteilles noires en rang : transmission + ombres ; tester Is Shadow Ray -> transparent.
7. Cibles de reflets : mesurer la photo (1,1-1,9 %), pas « 3-5 % » de mémoire.
8. Lot GPT : lancer via Bash run_in_background, vérifier la sortie (Start-Process caché = rien lancé sans erreur) ; lire log_<Nom>.txt si « Aucun PNG ».

9. **AgX desature les jaunes** (sachet « delave » : cause = la vue, pas le materiau ni la lumiere) : tester 4 rendus en 4 s (`--test diffus|std|neutral`) avant de toucher au materiau. Produits tres satures = vue **Khronos PBR Neutral**. Reflets de film plastique = **peu de cretes** (plis 4 mm, bump fin 0, bosses 12 mm), sinon reseau crepitant ; impression (chips) = crop net de la photo GPT, pas une planche 440 px (12/12).

10. **Photos GPT d'asset = un objet seul sur fond blanc** (13/12) : les photos en mise en situation troublent et se contredisent d'une image a l'autre. Une image par asset et par vue (face, 3/4, profil, detail).
11. **Photos GPT : l'objet ENTIER d'abord, puis les produits, puis la pièce vide ; toujours dire où va quoi** (13/12) : des pièces d'étagère isolées (montant, piètement) sortent incohérentes. Demander le meuble complet sur fond blanc (assemblage écrit : quelle pièce à quel endroit, même nombre, mêmes trous/couleurs), puis chaque produit seul. Autres vues du même objet : joindre l'image de face (`appel.ps1 -Images`) et ne changer que l'angle. Aussi : mur de portes frigo, porte d'entrée, mur, et SALLE VIDE pour construire la pièce avant d'y poser les assets.
12. **Direction validée par l'utilisateur (13/12)** : ordre de travail = salle vide, puis le meuble entier, puis chaque produit, puis on POSE les assets dans la scène. Pour CHAQUE élément, avoir des vues sous tous les côtés (face, dos, profil, dessus, dessous/pied, détail d'un coin ou d'une fixation) afin de comprendre ce qui se cache derrière et comment c'est fait ; une vue manquante = relancer GPT, jamais deviner. Toutes les vues d'un même objet partent de l'image de face jointe.
