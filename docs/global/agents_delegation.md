# agents_delegation.md — Mesures, prix et consigne de revue
> 22/12/2026 : outil `advisor` abandonné, remplacé par l'agent `relecteur` ; les mentions d'advisor ci-dessous sont périmées.

Les règles (modes d'effort, modèles, advisor, qui fait quoi, nombre d'agents, délégation, seuils, geste d'une ligne, limites 5 min / 30 appels / 100 000 caractères, interdit de contourner) sont dans `CLAUDE.md` : **voir CLAUDE.md** (source de vérité). Ce doc ne garde que les mesures et la consigne de revue.

## Mesures et prix

- Sonnet medium = high en qualité ; high ~1,6× plus cher. Sonnet 5.5 : même note qu'Opus, ~45-50 % moins cher.
- `architecte` (Opus medium) : ≈ 2,8 $ éq. l'appel (mesuré 26/11/2026 : ~1,5 M tokens lus, ~19 messages ; l'ancien chiffre 0,08 était faux, ×35). Appeler seulement sur déclencheur dur : test encore rouge après 2 corrections, contradiction test/doc, contournement tenté ; pas pour de simples doutes. Un `architecte` à chaque étape ou pour tout un plan coûte 2-3× plus cher qu'Opus seul.
- Bancs T9 (16/10) : plan d'`architecte` exigeant des commandes que la session ne peut pas lancer = 0/5 ; d'où « prévoir un repli ». Variante C (architecte systématique) coûte 1,6× A sans gain mesuré.
- Changer de MODÈLE en cours de conversation recrée tout le cache (changer seulement l'effort : non, corrigé 17/12) (≈ 2 × le contexte) ; note de passation ≈ 15 k.
- Un agent recrée ~20-30 k de cache au démarrage (mesuré 10-22 k le 12/10 ; 30-95 k et plus pour un agent qui lit beaucoup). `general-purpose` et `claude` : 5× plus chers (interdits dans settings.json).
- Un agent qui lit 270 k caractères a écrit 160 k tokens de cache (mesuré 12/10) ; deux agents de moitié coûtent moins qu'un seul gros (chaque message relit tout son contexte), ~15 k de démarrage en plus chacun.
- La durée n'est pas un critère d'arrêt d'un agent ; ce qui coûte : une pause > 5 min et un contexte qui grossit.

## Consigne de revue de code (à coller dans le prompt)

Relectures (Sonnet medium, lecture seule) : `chasseur-erreurs` (erreurs silencieuses Python/Qt/JS) et `securite-web` (secrets, XSS, CSP) ensemble, en parallèle, à la fin d'un chantier de code et avant une mise en ligne ; `seo` sur demande.

Ne signaler que si sûr à plus de 80 % ; pour HIGH/CRITICAL, citer ligne + scénario d'échec concret + pourquoi rien ne le rattrape, sinon baisser ou abandonner ; « aucun constat » est valide ; pas de remarques de style ni de « pensez à X » ; format `[GRAVITÉ] chemin:ligne` / problème / correction, puis tableau récapitulatif.

## Règles d'agents (24/10/2026, retours des sessions)

- `chercheur-web` indisponible → repli WebSearch/Explore en direct permis, mêmes 5 à 8 recherches ; une licence = 2 sources.
- `executant` : s'arrête après 3 mêmes erreurs ou si son correctif en crée plus qu'il n'en règle.
- `testeur` diagnostique avant de conclure « échec » (réglages par défaut, accents normalisés) et contrôle TOUT le lot (5 images sur 5).
- Rendu long : la commande de fin prévient aussi si le processus s'arrête avant la fin.
- Jamais `kill`/`taskkill` de tous les `python.exe` dans un prompt (cibler le PID).
