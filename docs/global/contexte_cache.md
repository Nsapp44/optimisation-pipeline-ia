# contexte_cache.md — Détails de contexte

Les règles (compaction, fin de sujet, changement de conversation, pause d'1 h, SUIVI.md règle dure, contexte léger, interdit de contourner) sont dans `CLAUDE.md` : **voir CLAUDE.md** (source de vérité). Ce doc ne garde que les détails techniques.

- Chaque message relit **toute** la conversation. Compaction automatique à **200 000 tokens** (`autoCompactWindow` dans `~/.claude/settings.json` ; hook `boucle_compact.py` alerte en cas de boucle). Compaction stratégique : aux frontières naturelles (fin d'une recherche avant de planifier, plan écrit dans un FICHIER avant d'implémenter, débogage terminé, approche ratée abandonnée), jamais en pleine implémentation ; todos et raisonnement intermédiaire ne survivent pas (CLAUDE.md, fichiers et git oui).
- **Coût fixe** : la base (outils, MCP, CLAUDE.md) est relue à chaque message.
- **Changement de conversation pendant un chantier** : voir CLAUDE.md (lot fini = point de passation possible si SUIVI.md propre et script de non-régression vert).
- **Pause de plus d'1 h = cache du fil perdu** (reprise = 2 × le contexte). Aucun garde automatique : écrire SUIVI.md avant toute pause (règle dans CLAUDE.md).
- **SUIVI.md** : un gros fichier coûte cher ; viser 5 Ko, 8 maximum (`suivi_regles.md`).
- **CLAUDE.md d'un projet : ~15 Ko maxi (≈ 150 lignes de 100 caractères)**, seulement ce qui sert à chaque message ; le détail va dans `docs/`. Le hook `~/.claude/hooks/claude_md_taille.py` signale un CLAUDE.md trop gros ; je lance alors le skill `menage-claude-md` à la fin de la tâche.
- **Docs d'abord** : voir CLAUDE.md. Consigne à `lecteur` : précise (ce qu'on cherche, ce qu'on veut en retour : signatures, valeurs, extraits) et rapport court.
