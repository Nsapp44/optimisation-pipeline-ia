# Contrôle à l'oeil : les 18 points et la charte du compte

Quand la lire : au moment de regarder les planches et de remplir le rapport.

## 2. Contrôle à l'oeil (fil principal, ou `lecteur` si > 3 images)

Regarder les 3 planches puis les `plein_*` des frames en alerte. Les mesures sont des indices :
une alerte sans défaut visible = OK (ex. « sature » sur la photo réelle à fond blanc = attendu).

| # | Point | Mesure du script |
|---|-------|------------------|
| 1 | Aucun halo/reflet orange sur le plateau | `halo_orange` (teinte 5-35°, sat 0,2-0,55) |
| 2 | Dessus des tuiles neutres, ni brûlés ni roses | `sature`, `rose` |
| 3 | Pas de voile laiteux | `voile_laiteux` (noir relevé, p2 lum > 35) |
| 4 | Plateau sombre, grain fin, pas de scintillement | `scintillement_sombre` (indice faible si caméra bouge) |
| 5 | Lettres/chiffres gravés entiers en zoom | oeil, `plein_*` du plan zoom |
| 6 | Stries de couches visibles | oeil, planche_impression |
| 7 | 1re couche et remplissage 60 % lisibles et neutres | oeil, planche_impression |
| 8 | Rien de coupé au bord, zone sûre respectée | `bords_contours` + cadre bleu |
| 9 | Transitions sans copie fantôme ni flash orange délavé | planche_transitions, `saut_brusque` |
| 10 | Plans de tête serrés, palette limitée, sous-titres lisibles | `hors_palette` + oeil |
| 11 | Impression logique : couches qui montent sans sauter, même nombre de pièces, caméra stable | `coupes_par_plan` (m1) |
| 12 | Pas de z-fighting (géométrie qui traverse, surfaces qui clignotent) | oeil, `plein_*` |
| 13 | Pas de texte doublé / fantôme | oeil |
| 14 | Logo, badge (« Simulation 3D » / « Photo réelle »), compteur présents | oeil |
| 15 | Hook lisible dès la frame 1 | `plein_f001.jpg` |
| 16 | Boucle : 1re et dernière image proches | `boucle.ok` (écart moyen ≤ 12) |
| 17 | Son : -17 ≤ LUFS ≤ -14, true peak < -1 dBFS, pas de silence anormal | `son.*` |
| 18 | Voix ≤ 60 % de la durée (si `--voix`) | `son.voix_part` |

Palette, résolution et durée max : selon la charte du compte.
Teinte saturée hors de la charte du compte = KO. `format_ok` du script ne connaît que 1080x1920 et `hors_palette` n'est qu'un indice (réglage à vérifier hors du compte d'origine) :
autre compte = contrôle à l'oeil contre la charte, le dire dans le rapport.
