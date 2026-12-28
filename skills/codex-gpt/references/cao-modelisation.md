# Dialogue de modélisation avec GPT

Quand la lire : l'utilisateur demande l'avis de GPT sur une modélisation, un script bpy, ou une comparaison de lumière. Ce n'est pas une autorisation de faire modéliser GPT : ce point attend l'utilisateur.

GPT est fort sur la géométrie, l'API et la méthode (ordre des fonctions, congés qui échouent, épaisseurs aux angles, stratégie d'esquisse). L'utilisateur veut des **allers-retours**, pas une question isolée : GPT propose, je relis et je teste.

1. **Lui donner de quoi répondre** : dans la tâche, mon script de construction en entier et les signatures de ma bibliothèque ; en images, la référence ET mon rendu actuel. Dire ce que ma bibliothèque sait faire (ex. congé uniforme seulement, pas de loft) pour qu'il choisisse une méthode réalisable.
2. **Dire ce qui ne va pas avec les mots de l'utilisateur**, mon état actuel (rayons posés, ce qui échoue) et mes contraintes dures (épaisseurs, ouvertures). Il chiffre alors honnêtement.
3. **Demander 4 livrables** : (A) cotes lues sur la référence ; (B) méthode dans l'ordre, pourquoi elle est robuste, alternatives rejetées ; (C) code exécutable dans mon style et mon langage, avec la sélection des arêtes et la fonction exacte de l'API ; (D) mesures de vérification.
4. **Relire, ne pas coller** : exécuter par étapes, mesurer volumes et épaisseurs, regarder la capture, confronter à `architecte`. Échec : lui renvoyer l'erreur exacte et les coordonnées, demander une variante. Plusieurs tours.
5. **Ses réserves sont utiles** (« pas validé dans le logiciel », « rayons non identifiables ») : les relever et les trancher avec l'utilisateur.
6. **Il signale une contradiction ou refuse de coder** : comparer d'abord fiche et code, la fiche périmée est la cause habituelle. Répondre par la décision (« voici ce qui est retenu »), dire ce qui est hors périmètre, et « si une valeur manque, pose une hypothèse en une ligne et continue ».
7. **Fin de chantier** : ce qui a marché (méthode, pièges de l'API) va dans les docs du projet. S'il faut changer ce skill : une ligne dans le fichier des demandes du dépôt pipeline.

## Image + script bpy en un jet
- Demander une image ET un script bpy de l'objet à partir de la photo. Fiche SANS texte visible à l'image : il le recopie dedans.
- Un jet de GPT contre plusieurs itérations chez nous n'est pas une comparaison équitable : le dire à l'utilisateur.

## Lumière
Comparer dans un studio neutre isolé, le même pour tous (un seul script de studio), jamais avec un ancien studio.
