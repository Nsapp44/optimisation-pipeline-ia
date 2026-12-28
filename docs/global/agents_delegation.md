# agents_delegation.md — Choix des agents et consigne de revue

Les règles (modes d'effort, modèles, qui fait quoi, nombre d'agents, délégation, seuils, geste d'une ligne, limites 5 min / 30 appels / 100 000 caractères, interdit de contourner) sont dans `CLAUDE.md` : **voir CLAUDE.md** (source de vérité). Ce doc ne garde que les détails et la consigne de revue.

## Coût et appel des agents

- `architecte` (Opus medium) coûte cher : l'appeler seulement sur déclencheur dur (test encore rouge après 2 corrections, contradiction test/doc, contournement tenté), pas pour de simples doutes, ni à chaque étape ou pour tout un plan.
- Plan d'`architecte` : seulement des commandes que la session peut lancer, avec un repli prévu.
- Changer de MODÈLE en cours de conversation recrée tout le cache (changer seulement l'effort : non) ; préférer une note de passation.
- Chaque agent recrée du cache au démarrage, plus encore s'il lit beaucoup. `general-purpose` et `claude` : bien plus chers (interdits dans settings.json).
- Deux agents à lecture moitié moindre coûtent moins qu'un seul gros (chaque message relit tout son contexte).
- La durée n'est pas un critère d'arrêt d'un agent ; ce qui coûte : une pause > 5 min et un contexte qui grossit.

## Consigne de revue de code (à coller dans le prompt)

Relectures (Sonnet medium, lecture seule) : `chasseur-erreurs` (erreurs silencieuses Python/Qt/JS) et `securite-web` (secrets, XSS, CSP) ensemble, en parallèle, à la fin d'un chantier de code et avant une mise en ligne ; `seo` sur demande.

Ne signaler que si sûr à plus de 80 % ; pour HIGH/CRITICAL, citer ligne + scénario d'échec concret + pourquoi rien ne le rattrape, sinon baisser ou abandonner ; « aucun constat » est valide ; pas de remarques de style ni de « pensez à X » ; format `[GRAVITÉ] chemin:ligne` / problème / correction, puis tableau récapitulatif.

## Règles d'agents

- `chercheur-web` indisponible → repli WebSearch/Explore en direct permis, mêmes 5 à 8 recherches ; une licence = 2 sources.
- `executant` : s'arrête après 3 mêmes erreurs ou si son correctif en crée plus qu'il n'en règle.
- `testeur` diagnostique avant de conclure « échec » (réglages par défaut, accents normalisés) et contrôle TOUT le lot (5 images sur 5).
- Rendu long : la commande de fin prévient aussi si le processus s'arrête avant la fin.
- Jamais `kill`/`taskkill` de tous les `python.exe` dans un prompt (cibler le PID).
