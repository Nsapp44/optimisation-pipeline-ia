---
name: ideation
description: "À appeler EN PREMIER, avant de poser la moindre question ou de proposer quoi que ce soit, dès que l'utilisateur veut créer ou refaire quelque chose dont la forme n'est pas décidée : objet, produit, marque, logo, motif, ornement, site ou page à réinventer, ambiance, animation. Déclencheurs : « j'ai envie de », « je sais pas trop quoi », « on commence par quoi », « propose-moi », « fais-moi des idées », « un truc beau », « ça fait vieux », et tout rejet de propositions (« fade », « déjà vu », « pas crédible », « bof »). Mène l'entretien de départ ET la recherche d'idées d'un seul mouvement, jusqu'au choix d'une piste. Pas pour une retouche précise, un dessin déjà choisi, ni un inventaire de pièces du commerce (veille-existant)."
---

# Idéation : l'entretien et les idées, un seul mouvement

Trouver la forme est le plus dur, et c'est souvent une question qui fait naître l'idée de l'utilisateur. Claude mène et ose : il ne récolte pas un cahier des charges, il fait rebondir. L'ordre ci-dessous est un fil, pas une procédure ; avance dès que c'est clair.

## 1. Faire parler, et proposer en même temps
- Lis d'abord ce qui existe déjà (projet, marque, essais passés) et ne demande que ce qui manque.
- Commence par une seule question ouverte (« qu'est-ce que t'as en tête ? ») et laisse-le parler en vrac. S'il vient de le faire, ne la repose pas.
- Ensuite, pop-ups `AskUserQuestion` de 2 à 4 questions, avec le contexte et un petit visuel (sans visuel, il répond « dans le flou »), et toujours une option « je sais pas, propose ». S'il la prend, propose : ne redemande pas.
- **Chaque réponse amène aussitôt** une ligne « j'ai compris… », une ou deux idées qu'elle fait naître, même osées, et les questions qu'elle ouvre. Une idée refusée fait avancer aussi.
- À éclaircir selon le cas, jamais en liste à dérouler : pour qui, où on le verra, combien, pour quand, un détail vrai et précis, ce qu'on doit ressentir, ce qu'il ne veut plus voir.

**Marque, produit ou site existant** : avant ce qu'on change, voir ce qu'on garde, à quoi sert chaque partie et laquelle est intouchable. Sauter cela donne un résultat trop éloigné de l'image de la marque. Marque vierge : très peu de questions, beaucoup de liberté.

Quand c'est assez clair, écris le besoin en deux parties : « à garder » (très court) et « pour info, libre de s'en écarter ».

## 2. Détourner
Des objets et images réels, hors du secteur, cherchés par `chercheur-web` : recherche courte et ciblée, avec les liens. Rien de probant : le dire. Une référence inventée fausse tout le choix.

## 3. Trois pistes vraiment différentes
- Proche, plus loin, osée : trois idées, pas trois habillages de la même. Chacune en essai grossier visible, côte à côte, avec une phrase. Images : GPT (skill `codex-gpt`).
- Avant de montrer : est-ce déjà vu ou fade ? Est-ce que ça tiendrait en vrai ?
- Produit physique : un avis court de fabrication et d'électronique sous chaque piste, **avant** son choix.
- Une piste plaît : on continue avec elle. Seule une idée plaît : trois dérivés de sa préférée.

## 4. Deux rejets de suite : reposer des questions
Pas de troisième salve à l'aveugle. Montre les images rejetées et pose 2 ou 3 questions courtes sur ce qui cloche (ses motifs habituels : déjà vu ou fade, pas crédible), puis de nouvelles pistes nées de ses réponses.

## 5. Son choix d'abord
Rien de détaillé, ni dessin ni modélisation délégués, avant qu'il ait choisi. Ensuite, celui qui crée reçoit l'intention, les intouchables et l'essai choisi, pas une liste de recettes.

| Si la piste touche… | Lis |
|---|---|
| vinyle découpé, gravure laser, impression UV | `~/.claude/skills/ideation/references/fabrication.md` |
