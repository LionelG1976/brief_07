## Contexte

L'inspecteur d'académie en charge des collèges du Rhône souhaite récupérer la liste des collèges qui, aujourd'hui, ne sont pas classés en réseau d'éducation prioritaire (REP ou REP+). L'objectif est d'actualiser cette liste, au besoin.

## Question

À la **rentrée 2024-2025**, quels sont les collèges **publics** du Rhône,  qui ne font pas partie de du réseau d'éducation prioritaire mais dont l'IPS est inférieur à celui des établissements classés REP/REP+ ?

## Données nécessaires

Nous utiliserons les fichiers contenus dans le dossier `data` :
* **`annuaire-rhone.csv`** : établissements ouverts du Rhône (1 553 lignes)
* **`ips-colleges-rhone.csv`** : IPS des 173 collèges du Rhône, rentrée 2024-2025
* **`ips-lycees-rhone.csv`** : IPS des 115 lycées du Rhône, rentrée 2024-2025

**Clé de jointure :** Ces 3 fichiers sont reliés par le **code UAI** (colonne `uai` dans les deux fichiers IPS, correspondant à la colonne `identifiant_de_l_etablissement` dans l'annuaire).

## Indicateurs

* Les seuils d'IPS calculés dans le cadre de cette étude, et à partir desquels un établissement peut, potentiellement, être intégré au réseau d'éducation prioritaire.
* L'IPS moyen (et la part sous le seuil) des collèges publics du Rhône selon leur catégorie d'appartenance.
