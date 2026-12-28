# Règles matière issues d'un audit (21/11/2026)

Quand la lire : avant toute passe de porte 3 sur du métal, de la rouille ou une pièce tournée/à lèvres. Règles validées par l'utilisateur le 21/11/2026. Les règles de méthode générales (mesure qui sépare, échelle, câblage) sont dans `~/.claude/skills/blender-methode-fidelite/references/pipeline-asset-isole.md`.

3. **Mesurer séparément métal propre, métal terni et rouille** : trois zones de la réf, trois séries de mesures (couleur, rugosité apparente, contraste local), trois cibles. Une moyenne sur toute la pièce cache l'erreur et fait régler la mauvaise matière.
4. **Deux matières différentes ne lisent jamais la même carte** (même image bruit/saleté/relief). Contrôle avant rendu : corrélation du motif entre pièces voisines < 0,3 (corrélation de Pearson des cartes ou de crops en niveaux de gris, même taille). Sinon décaler l'échelle/l'offset ou générer une carte distincte.
5. **Pièce de révolution ou à lèvres** (hublot, joint, cuve, bague) : bruit 3D en coordonnées Objet, ou UV dépliés proprement ; JAMAIS projection plane (étirement sur les flancs, couture visible). Vérifier en crop de profil.
