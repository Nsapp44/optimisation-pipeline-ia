# Inventaire des sources lumineuses d'un concept

Quand le lire : avant de placer la première lampe d'une scène refaite d'après une image concept.

## Méthode
1. Passer le concept en gris, repérer les zones claires (haut, milieu, bas, gauche, droite), noter leur position en % de l'image.
2. Pour chaque zone claire, répondre : quelle source physique l'explique ? Catégories :
   - extérieur (jour/nuit/brume) entrant par vitres, soupiraux, portes ;
   - luminaire visible (plafonnier, applique, lampe posée), allumé ou éteint dans le concept ;
   - néon / tube / enseigne ;
   - écran LCD, voyant, hublot lumineux ;
   - reflet (sol mouillé, métal, vitre) : n'est PAS une source, il vient d'une source déjà listée.
3. Zone claire sans source plausible : relire le concept (zoom) ; toujours rien = noter « inexpliqué », ne pas inventer de lampe, le dire dans le rapport.
4. Zone sombre : noter aussi (ce qui est sombre dans le concept doit le rester : pas de lampe d'appoint).
5. Élément orange ou lumineux étrange (aplat sur une vitre) : écrire ce que c'est dans le concept (reflet, lueur extérieure, enseigne, tache) ET ce que c'est dans le rendu (matériau émissif ? lampe ? reflet du sol ?).

## Modèle de tableau (à écrire avant tout placement)
| Source | Où dans le concept | Type de light 3D | Puissance de départ / taille | Effet attendu |
|---|---|---|---|---|
| Lumière extérieure par vitres | gauche, 20-60 % hauteur | area, grande, derrière les vitres | faible, douce | reflets sur sol, ombres des vitres |
| Néon X | haut droite | émetteur du mesh | sous la référence | halo local |
| Écran LCD | bas gauche | émissif faible | très faible | lueur locale |

Contrôle final : chaque light de la scène a une ligne dans ce tableau ; une light sans ligne est supprimée.
