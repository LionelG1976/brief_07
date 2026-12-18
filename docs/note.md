## Le contexte

Au travers de cette étude, nous cherchons à identifier les collèges du Rhône possédant un IPS aussi bas que ceux classés en éducation prioritaire, et qui aujourd'hui n'en font pas partie.

Cette étude doit permettre au commanditaire, à savoir l'inspecteur académique, de repérer ceux sur lesquels une étude pourra être approfondie.

## La méthode

L'étude portera sur la comparaison entre l'IPS des collèges du Rhône hors éducation prioritaire et la calibration d'un seuil défini via des outils statistiques. La méthode de calcul de ce seuil sera présentée au cours de l'étude, donnée auparavant et validée par le commanditaire.

## Les données

Pour mener à bien cette étude, 3 fichiers ayant pour source le portail [data.education.gouv.fr](https://education.gouv.fr) (Direction de l'Évaluation, de la Prospective et de la Performance) ont été utilisés, à savoir :
* L'annuaire des établissements du Rhône
* Les IPS des collèges du Rhône : rentrée scolaire 2024/2025
* Les IPS des lycées du Rhône : rentrée scolaire 2024/2025

## La qualité des données

Les données de l'annuaire ont été nettoyées pour supprimer les lignes en doublon et ne conserver qu'un code UAI par établissement (11 lignes supprimées).

Pour cette étude, nous n'avons gardé dans la table `établissements` que les collèges qui avaient un IPS renseigné, soit **173 établissements**.

## Les constats

* Les IPS des collèges publics REP/REP+ se situent entre **69,1 et 92,6**.
* L'IPS le plus bas des collèges publics hors éducation prioritaire est de **79,6**, lorsque la moyenne se situe à **109,8**.

## Les résultats

Une dizaine de collèges publics du département du Rhône actuellement hors REP/REP+ ont un IPS bas, proche de ceux appartenant au Réseau d'éducation prioritaire. Ces établissements ont pu être identifiés à partir des seuils calculés via deux méthodologies :

| Méthode | Seuil |
| :--- | :---: |
| IPS maximal des collèges REP/REP+ majoré d'un intervalle de 5 % | **97,23** |
| Calcul d'une borne haute via l'écart interquartile (IQR) | **95,5** |


Les deux listes d'établissements obtenues ont été transmises au commanditaire.

## La conclusion

On a vu qu'un certain nombre de collèges (12 environ) présentent un IPS inférieur aux seuils de **95,5** et **97,2** définis suite à nos analyses statistiques. Cette liste de collèges pourra ensuite faire l'objet d'une étude approfondie, en croisant d'autres indicateurs tels que le taux de mention au brevet ou encore la valeur ajoutée des établissements.

## La recommandation

* La priorité pourrait porter, dans un premier temps, sur le **top 5 des établissements** (ceux qui ont l'IPS le plus bas) à visiter.
* Cette liste de collèges pourrait, par la suite, faire l'objet d'une étude approfondie, en intégrant d'autres indicateurs tels que le taux de mention au brevet ou encore la valeur ajoutée des établissements.
