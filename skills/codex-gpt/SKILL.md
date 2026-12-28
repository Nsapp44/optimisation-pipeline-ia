---
name: codex-gpt
description: "Appeler GPT par Codex (ChatGPT) : TOUTE image à produire ou retoucher (décor, fond, illustration, texture, icône, planche, photo), GIF ou MP4 généré, second avis CAO, test de lumière ; secours quand un bug de code résiste à Sonnet (2 essais) puis à `architecte` ; et, sur demande de l'utilisateur, code ou relecture par Codex. Pour une image, l'appel est d'office ; pas de réponse ou quota épuisé = le dire à l'utilisateur. Modélisation par GPT : en discussion, rien de figé."
---

# Parler à GPT par Codex

## Quand
- **Image manquante ou à retoucher : j'appelle GPT d'office**, sans redemander (accord durable de l'utilisateur, 16/11 et 19/11). Détourage, assombrissement et animation en calques (GSAP, Blender) : moi ensuite.
- **Objet à nous dans une photo ou un décor : GPT ne peint que le décor**, jamais l'objet, appel neuf à chaque essai. 
- **Vrai blocage de code** (Sonnet a échoué 2 fois, puis `architecte` n'a pas débloqué) : secours d'office, UNE passe d'avis. `EXECUTANT.md`.
- **Sur demande de l'utilisateur seulement** : code, relecture, avis CAO ; et le visuel fait en code (maquette, UI, CSS, logo, animation), sinon Opus.
- **Modélisation par GPT : en discussion, aucune règle figée**, attendre l'utilisateur. D'ici là, modéliser = Opus seul (`<depot-pipeline>/outils/seul.py`) pour Blender, `architecte` pour la CAO.

## Modèles
Choix de l'utilisateur (23/12), toujours les dernières versions :
- **Images : `gpt-6.3-astra`.** Repli : `gpt-6.2-astra`, `gpt-6.2-sol`.
- **Code (écriture, relecture, analyse) : `gpt-6.2-sol`** ; `gpt-6.3-sol` dès que `~/.codex/models_cache.json` le liste. **Jamais `gpt-6-sol`.**
- **Secours : `gpt-6.3-astra` high, lecture seule** (`cx.sh secours`). Indisponible = le dire et continuer sans.
- **Toujours écrire `-Modele gpt-6.3-astra`** pour une image : le défaut de presque toutes les copies du script est un ancien modèle.
- « Model metadata not found » = Codex trop vieux : `references/script-et-pannes.md`.

## Lancer
GPT ne voit que le texte de la consigne et les images jointes, pas les fichiers du projet. Dans le projet : un dossier `_codex\` et un dossier `ref\` (le créer, sinon la copie du PNG échoue), avec :
- `_codex\appel.ps1` : s'il manque, l'écrire (script non fourni dans ce dépôt : un appel à la fois, accents corrects) ;
- `_codex\base_fiche.txt` : en anglais, jointe à CHAQUE appel. Produit, cotes en mm, matière et fabrication, interdits, style. **Source unique des décisions** : à jour après chaque décision de l'utilisateur, l'ancienne gardée en `_avant` ;
- `_codex\tache_<nom>.txt` : la demande, avec les extraits de documents utiles collés dedans (pas d'option pour joindre un `.md`).

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File _codex\appel.ps1 -Tache _codex\tache_x.txt -Nom x -Modele gpt-6.3-astra -Images ref\a.png,ref\b.png -Image
```
- `-Image` : demande une image et la copie dans `ref\gpt_<Nom>.png`. Sans `-Image` : réponse texte dans `_codex\rep_<Nom>.txt`. Chemins relatifs à la racine du projet.
- **En arrière-plan** (`run_in_background`, sans `&`), 1 à 6 min : ne pas surveiller, avancer sur autre chose.
- **Images : un seul appel à la fois**, sinon le script peut copier le PNG d'un autre appel. Vérifier ensuite qu'aucun processus de cet appel ne reste.
- Jamais d'image protégée en entrée. Jamais d'identifiants dans le chat ni dans un fichier.
- **Jamais `--dangerously-bypass-approvals-and-sandbox`** (accès total au PC) sans accord explicite de l'utilisateur.

## Bien demander
- **Un appel = un livrable** (une vue, une question). Briefer comme un collègue : résultat voulu, contraintes, ce qui sera vérifié, ce qu'est « fini ». Pas de « sois bref ». S'il signale une contradiction, comparer d'abord la fiche au projet (souvent périmée) et lui répondre par la décision retenue.
- Les cotes écrites priment sur les images : ne pas joindre un ancien PNG aux cotes périmées.
- Image technique : d'abord le plan en texte (« liste les vues et cotes que tu vas dessiner, signale les manques »), le corriger, puis UNE image, puis des retouches ciblées. Contradiction entre fiche et référence : la trancher avec l'utilisateur AVANT l'image.
- Retouche (planche, illustration ; jamais un décor qui reçoit notre objet) : « Edit the attached image (image 1 = your previous sheet). Keep everything else. Apply ONLY: 1) … 2) … », par vue, jamais tout refaire de zéro.

## Contrôler, puis montrer
1. Ouvrir l'image et la vérifier **point par point** (cotes, consignes ignorées, proportions). Lire les réserves que GPT écrit.
2. **Montrer à l'utilisateur (SendUserFile) avec mes remarques, bon et faux**, et attendre son accord avant de modéliser, d'intégrer ou de figer. GPT peut se tromper, moi aussi en le jugeant ; le faire dès qu'un résultat sert de base, pas seulement à la fin.
3. Noter dans le `DESIGN.md` du projet : fichier de tâche, image obtenue, verdict de l'utilisateur.

## Pas de réponse ou quota épuisé
Réponse vide ou absente : lire la fin de `_codex\log_<Nom>.txt` avant de croire à un bug. « usage limit … try again at HH:MM » = quota épuisé.
- **Le dire à l'utilisateur**, avec l'heure de retour. Pas de relance en boucle, pas de dessin de remplacement sans le signaler.
- Avancer sur le reste, relancer à l'heure indiquée ; tâche et fiche restent prêtes.
- L'appli OpenAI montre le % RESTANT, l'inverse de Claude : convertir.

## Références (à ouvrir seulement dans le cas dit)
Dossier : `~/.claude/skills/codex-gpt/`

| Si | Lis |
|---|---|
| objet ou produit à intégrer dans une photo ou un décor, échelle fausse, objet penché | `references/objet-dans-photo.md` |
| GIF, MP4, boucle, planche de poses | `references/gif-mp4.md` |
| avis CAO, dialogue de modélisation, script bpy demandé à GPT, comparaison de lumière | `references/cao-modelisation.md` |
| première installation du script, erreur d'appel, fichier non écrit, série d'appels, itérer sur une image, coût, choix entre modèles | `references/script-et-pannes.md` |
| blocage de code (secours), code, relecture, enquête ou recherche par Codex (`cx.sh`), équilibre des quotas | `EXECUTANT.md` |
| prompt de plan ou de coupe d'un produit à modéliser | skill `prompts-chatgpt-images` |
