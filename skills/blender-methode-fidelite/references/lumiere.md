# Lumière : liste de contrôle (porte 2 et rendu fade, noir ou brûlé)

[V] = vu dans une source. [NV] = non vérifié : à tester en headless 5.0.1 avant de s'y fier.
Réglages détaillés (exposition mesurée, néons, volumes) : `blender-lumiere-fidelite/references/cinema-exposition-brume-neons.md`.

## Porte 2 : lumière en rendu argile (repris du SKILL.md)
- Matériau gris unique sur toute la scène. On compare la répartition de la lumière au concept passé en gris : où sont les zones claires, rapport haut/bas, direction et dureté des ombres.
- Corriger les sources (position, taille, puissance, couleur), une à la fois.

## Règles de lumière
1. Clé nette + remplissage faible + au moins un contre-jour. Un rapport clé/remplissage trop bas = image plate. Repères : 2:1 doux, 4:1 normal, 8:1 dramatique ; contre-jour à 50-100 % de la clé. [V]
2. Pas de plafonnier central unique : sources loin et en profondeur. [V]
3. Une source visible (néon, lampe) est doublée d'une lumière hors champ qui imite ce qu'elle éclaire. [V]
4. Contraste de température : chaud ~3200 K contre froid 5500-6500 K (nœud Blackbody) ; jamais de blanc pur. [V partiel]
5. Dehors sombre mais jamais noir : monde bleu très faible. [V]
6. Néons : mesh émissif, ou area cachée à côté ; tester le bruit des deux. [V]
7. Light tree activé ; au moins 4 rebonds diffus ; clamp indirect 5-10 ; débruitage OpenImageDenoise (avec passes Albedo et Normal : [NV]). [V]
8. Light linking / shadow linking (Cycles 4.0+) pour un contre-jour sur un seul objet : `light_linking.receiver_collection` et `blocker_collection`. [V]
9. Brume : cube avec `ShaderNodeVolumePrincipled`. Densité = 3,912 / visibilité en mètres. Anisotropie 0,6-0,85 pour des rayons visibles. Décocher Volume Scatter sur les lumières à ne pas embrumer. [V]
10. Gobos / IES pour un éclairage non uniforme ; aucune source IES CC0 confirmée. [NV]
11. Gestion des couleurs : AgX (défaut depuis 4.0) peut paraître fade : régler exposition + Look, vérifier en False Color. [V, forums] Exposition de nuit 0,1-0,35 par `view_settings.exposure`. [V]
12. Glare / Bloom au compositeur 5.0 : `scene.compositing_node_group`, nœud `CompositorNodeGlare` réglé par sockets (Type, Threshold, Strength, Size), plus de nœud Composite. Bloom repère 1,0 / 0,55 / 0,6. [V]
13. Test de silhouette : image réduite en gris ; si la zone d'intérêt ne se lit plus, c'est plat. [V]
14. Passes séparées (intérieur, fenêtres) recombinées au compositeur. [V]
15. Règle nouvelle : la nuit n'est pas une teinte bleue. Garder le contraste, des flaques chaudes, des silhouettes sombres, une saturation réduite.

## Light map / bake
Inutile pour un rendu Cycles hors temps réel (la lumière globale est déjà calculée à chaque image). Utile seulement pour le web / temps réel (glTF + 2e UV), pour précalculer une AO, ou pour figer des cartes procédurales en images. `bpy.ops.object.bake(type='COMBINED'|'DIFFUSE', pass_filter=...)`, marge 16 px ; à refaire à chaque changement de lumière. [V]

## Contrôle automatique du rendu
Script non fourni dans ce dépôt (voir le skill `blender-lumiere-fidelite`, references/controle-rendu.md). Seuils à appliquer :
- Moyenne de luminance < 0,05 : image noire.
- Plus de 5 % de pixels > 0,98 : brûlé.
- Écart-type < 0,02 : plat.
- Nuit : viser une moyenne de 0,08 à 0,25 (sinon verdict HORS_NUIT).
- Rappel : l'exposition globale ne sert pas à compenser des lumières faibles (voir `blender-lumiere-fidelite/references/cinema-exposition-brume-neons.md`, règle 1).
