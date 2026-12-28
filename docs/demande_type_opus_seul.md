# La demande envoyée à un Claude seul (modèle)

Tiré des demandes qui ont donné les résultats préférés. Entre 80 et 450 mots.

**Pour quoi** : page animée, vidéo, 3D, marque, logo. Un document part chez `doc-haut-de-gamme` ; une application ou un site chez `architecte`, puis `executant-ui` (voir `recettes_validees.md`).

Sonnet fait l'entretien, puis remplit ces sept lignes. Il TRIE, il n'interprète pas.

1. **Quoi**, en une phrase, et à quelle étape on est (piste à choisir, ou direction choisie à pousser).
2. **Son message, ENTIER et mot pour mot**, recopié tel quel, jamais découpé ni résumé. Après un entretien : ses réponses qui parlent de l'idée, de l'envie, des rejets, telles quelles. Produit déjà travaillé : chercher d'abord ce qu'il en a déjà dit et la version qu'il a préférée (`recettes_validees.md`, `DERNIERE_VERSION.md`), et joindre ses mots et le fichier.
3. **Les fichiers** : photos, rendus, fiche des faits, version choisie. Ce qui doit rester reconnaissable.
4. **À rendre** : noms des fichiers, nombre de pistes.
5. **Les vraies limites** : celles qu'il a dites, tailles, cotes, dossier où écrire. Sonnet n'en ajoute aucune de son cru.
6. **La liberté** : « le reste est libre, si tu as mieux, fais mieux ».
7. **Regarder** : « regarde ton résultat en images et corrige avant de rendre ».

Produit réel en photo, vidéo ou 3D : « l'objet lui-même reste le vrai, attache et détails compris ; tout ce qui l'entoure (décor, formes, papier découpé, transitions) est libre ». Ne plus écrire « ses images restent intactes » : les pages faites avec cette phrase ont donné des blocs de couleur et de grosses lettres.
Page animée : `--skills animation` possible (les 6 skills d'animation). Un vote pour, un contre : sans skill par défaut.
3D Blender d'un objet : `--skills blender-methode-fidelite,blender-modelisation-bpy,blender-lumiere-fidelite,blender-textures-relief,blender-analyse-lumieres` conseillé (préféré à l'aveugle, un tirage).
Durée et plafond : par défaut 40 min et 5 $. Vidéo ou 3D : `--duree 115 --budget 8` (une vidéo réussie a pris 64 min).

Jamais dedans : méthode, étapes à suivre, conseil de style, solution imaginée par Sonnet, liste de skills. Une hypothèse de Sonnet s'écrit « pas sûr : … ».

**Contrôle avant d'envoyer** : Sonnet montre à l'utilisateur les lignes 1 et 2 (« j'ai compris ça »). Il corrige en une phrase.
**Après** : ses retours repartent mot pour mot vers le MÊME Opus (`outils/seul.py --reprendre`).
**Passer la conversation sur Opus** (pour l'entretien et le tri ; la création part quand même par `seul.py`) : la forme n'est pas trouvée et il faut réagir plusieurs fois (maquette, marque, idée floue), ou deux retours de suite « ce n'est pas ça ».

Mesuré (votes à l'aveugle) : une demande écrite par Sonnet tient la comparaison avec la demande d'origine. Sonnet rédige donc ; pas d'Opus rédacteur en plus.
