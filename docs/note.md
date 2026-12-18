# Note Brief 07

## LE CONTEXTE
Au travers de cette étude, nous cherchons a identifier les collèges du Rhône possédant un IPS aussi bas que ceux classer en éducation prioritaire, mais qui aujourd'hui n'en font pas partie.
Cette étude doit permettre au commanditaire, à savoir l'inspecteur académique, de reperer ceux sur lequels une étude pourra être approfondie.

## LA METHODE
L'étude porte sur la comparaison entre l'IPS des collèges du Rhône hors éducation prioritaire et une valeur seuil.
La méthode de calcul de cette dernière sera présentée au cours de l'étude, donnée auparavant validée par le commanditaire.

## LES DONNEES
Pour mener à bien cette étude, 3 fichiers ayant pour source le portail data.education.gouv.fr ont été utilisé, à savoir : l'annuaire des établissements du Rhône, les IPS des collèges du Rhône et celui des IPS des lyçées du Rhône, ces deux derniers ayant pour millésime la rentrée scolaire **2024/2025**. Ces données sont accéssibles sous Licence Ouverte 2.0.

## LA QUALITE DES DONNEES
Les données de l'annuaire ont été nettoyé pour supprimer les lignes en doublon et ne conserver qu'un code UAI par établissement : 11 lignes supprimées.
Les données du fichier IPS ont été nettoyé: 59 collèges sans IPS ont été neutralisé.

## LES CONSTATS
| Appartenance EP            |   Nb collèges |   IPS moyen |   IPS max |   IPS min |
|:---------------------------|--------------:|------------:|----------:|----------:|
| REP                        |            17 |        83.9 |      92.6 |      77.8 |
| REP+                       |            16 |        76.3 |      85.2 |      69.1 |
| hors éducation prioritaire |            83 |       109.8 |     147.6 |      79.6 |

L'IPS minimum des collèges hors éducation prioritaire est de **79,6%**, c'est inférieur à la moyenne des IPS des collèges **REP**.

On peut observer qu'il existe des disparités entre les collèges publics du Rhône, en fonction de leur appartenance aux différentees catégories d'éducation prioritaire.

L'étude a également démontré que 36 des 83 collèges classés hors éducation prioritaire présentaient un IPS inférieur à l' IPS national, soit **43,4%**.

## LES RESULTATS
2 hypothèses ont été évoqué concernant le seuil.
- Hypothèse 1 : On retient la valeur max de l'IPS des établissements en REP/REP+, et on y ajoute une marge de 5 %. Cette valeur a été choisie de façon arbitraire.
- Hypothèse 2 : On retient la borne haute des établissements en REP/REP+, en utilisant le 3eme quartile + 1.5 fois l'écart inter-quartile. Cette valeur est calculée et ne souffre d'aucune contestation.

C'est cette dernière que nous privilégierons.

## LA CONCLUSION
L'étude montre qu'un certain nombre de collèges (12, selon la seconde hypothèse) présentent un IPS inférieur au seuil retenu. Ces établissements pourront faire l'objet d'une étude approfondie :

| Collèges sous le seuil d'IPS   | Commune          |   IPS |
|:-------------------------------|:-----------------|------:|
| Collège Paul Vallon            | Givors           |  79.6 |
| Collège Frédéric Mistral       | Feyzin           |  89   |
| Collège Boris Vian             | Saint-Priest     |  89.2 |
| Collège Gérard Philipe         | Saint-Priest     |  90.3 |
| Collège La Platière            | Thizy-les-Bourgs |  90.5 |
| Collège Simone Veil            | Saint-Priest     |  92.1 |
| Collège les Battières          | Lyon             |  93.3 |
| Collège Jean Macé              | Villeurbanne     |  93.3 |
| Collège Laurent Mourguet       | Écully           |  93.3 |
| Collège Sainte-Marie           | Cours            |  94.3 |
| Collège Louis Jouvet           | Villeurbanne     |  94.5 |
| Collège Maurice Utrillo        | Limas            |  94.7 |


## LA RECOMMANDATION
La priorisation pourra être donner aux établissements se situant en haut de la liste obtenue.
L'IPS est un indicateur possédant une fiabilité intéressante pour ce genre d'étude, mais pas suffisant. Afin d'approfondir la reflexion, il pourrait être accompagné par le taux de reussite au brevet, ou encore la valeur ajoutée du collège.