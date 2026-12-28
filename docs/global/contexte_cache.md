# contexte_cache.md — Mesures et détails de contexte

Les règles (compaction, fin de sujet, changement de conversation, pause d'1 h, SUIVI.md règle dure, contexte léger, interdit de contourner) sont dans `CLAUDE.md` : **voir CLAUDE.md** (source de vérité). Ce doc ne garde que les mesures et détails techniques, datés.

- Chaque message relit **toute** la conversation. Compaction automatique à **200 000 tokens** (réglage relu dans `settings.json` le 23/12/2026 ; 160 000 au 27/10 ; 130 000 le 26/10 bouclait car le contexte repart à ~110 k après compaction ; hook `boucle_compact.py` alerte si 2 compactions en < 15 min ; hook PreCompact à 10 s) (`autoCompactWindow` dans `~/.claude/settings.json`). Compaction stratégique : aux frontières naturelles (fin d'une recherche avant de planifier, plan écrit dans un FICHIER avant d'implémenter, débogage terminé, approche ratée abandonnée), jamais en pleine implémentation ; todos et raisonnement intermédiaire ne survivent pas (CLAUDE.md, fichiers et git oui).
- **Coût fixe** : base ≈ 78 k tokens relus à chaque message (outils ≈ 39 k, MCP ≈ 21 k, CLAUDE.md ≈ 8 k, mesuré 11/10).
- **Changement de conversation pendant un chantier** : règle assouplie le 26/10/2026, voir CLAUDE.md (lot fini = point de passation possible si SUIVI.md propre et script de non-régression vert).
- **Pause de plus d'1 h = cache du fil perdu** (reprise = 2 × le contexte). Le hook `pause_longue.py` a été SUPPRIMÉ (il n'existe plus dans `hooks/`) : plus aucun garde automatique, écrire SUIVI.md avant toute pause (règle dans CLAUDE.md). Corrigé 17/12.
- **SUIVI.md** : 33 Ko = coûteux (mesuré 12/10) ; viser 5 Ko, 8 maximum (`suivi_regles.md`).
- **CLAUDE.md d'un projet : ~15 Ko maxi (≈ 150 lignes de 100 caractères)**, seulement ce qui sert à chaque message ; le détail va dans `docs/`. Le hook `~/.claude/hooks/claude_md_taille.py` signale un CLAUDE.md trop gros ; je lance alors le skill `menage-claude-md` à la fin de la tâche.
- **Docs d'abord** : voir CLAUDE.md. Consigne à `lecteur` : précise (ce qu'on cherche, ce qu'on veut en retour : signatures, valeurs, extraits) et rapport court.

## Mesure du 27/10/2026 (jsonl des dernières 24 h, dédoublonné par requestId)

- Base relue par requête (cache read moyen) : **92-104 k tokens** dans toutes les sessions, contre ≈ 78 k notée le 11/10 : **+15-25 k** (plus d'outils/MCP/skills/agents, CLAUDE.md ≈ 21 Ko). Pas mieux, mais cohérent avec les ajouts de config ; la compaction à 160 k borne le reste.
- Plus grosses sessions : projet A Opus 39 M cr / 407 req ; projet B Sonnet 35 M / 381 req ; Opus 25 M / 246 req.
- Anomalie cache creation (une session en worktree, Opus, 87 req) : cw 2 464 k. Seulement **286 k = 3 redémarrages à froid** (~95 k chacun, pauses > 1 h). **2 084 k = écritures incrémentales de 34-52 k par tour** (maquette volumineuse : gros fichiers/images ajoutés au contexte à chaque tour). Cause = contenu lu, pas changement de modèle (78 req toutes en Opus 5.5). Session absente de la liste : non interrogée, déduction à confirmer.
- Taille du 1er tour d'une session (base au démarrage, médiane par jour, sessions principales) : 38-47 k du 04 au 17/10, **65-75 k du 20 au 27/10** (+20-25 k, saut entre le 17 et le 20/10). Parts mesurées : CLAUDE.md 21 Ko ≈ 6-7 k ; 21 skills (descriptions 5,3 Ko) ≈ 1,5 k ; agents (4 Ko) ≈ 1,2 k ; MEMORY ≈ 0,3 k. Reste (~55 k) = invite système, outils, extensions de l'application : non découpé. Note : la « base ≈ 78 k » du 11/10 n'était pas la même mesure que ce 1er tour (45 k le 11/10).

## Mesure détaillée 25-27/10/2026 (123 fichiers jsonl, 3 jours, dédoublonné par requestId)

- Unité « équivalent entrée » = cw×1,25 + cr×0,1 + sortie×5 (ratios usuels, pas des dollars). Total ≈ 82 M : sessions principales 57,5 M (27 sessions, 2 866 req), sous-agents 24,8 M (96 agents, 1 988 req, 30 %).
- Par modèle : Sonnet 48,5 M, Opus 30,7 M, Haiku 3,0 M. Opus = 37 % du total avec seulement ~1/4 des requêtes.
- 4 sessions = 40 % du total : projet C Sonnet 10,8 M (554 req) ; projet A Opus 10,2 M (407 req) ; projet B Sonnet 6,9 M (381 req) ; projet A Opus 5,1 M (251 req).
- Pics de contexte : 182-236 k sur 5 sessions (Opus/Sonnet), donc **au-dessus des 160 k de compaction auto** : à vérifier (réglage non appliqué à ces sessions/worktrees ?).
- Résultats d'outils (~16 M tokens sur 3 jours) : captures lues par Read = 77 % du volume (425 images, presque toutes dans les sous-agents testeur/executant-ui, donc voulu), Read texte 11 %, Bash 4 %, Grep 2 %.
- Redémarrages à froid (cache lu = 0, >30 k écrits) : 3-4 par grosse session (pauses > 1 h).
