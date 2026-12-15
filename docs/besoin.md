"""Contexte : qui demande, et pour quelle décision"""
L'inspecteur d'académie en charge des collèges du Rhône souhaite récuperer la liste des collèges qui aujourd'hui ne sont pas classés en réseau d'éducation prioritaire. L'objectif étant d'actualiser cette liste, au besoin.

"""Question : une phrase, avec le périmètre (quels collèges, secteur, rentrée) et le seuil"""
Au travers de ce brief, nous allons chercher à identifier les collèges du Rhône qui ont un IPS aussi bas que ceux de l'éducation prioritaire, mais qui n'en font partie.

"""Données nécessaires : les tables, et la clé qui les relie"""
Nous utiliserons les fichiers contenus dans le dossier data:
- annuaire-rhone.csv : établissements ouverts du Rhône, 1 553 lignes
- ips-colleges-rhone.csv : IPS des 173 collèges du Rhône, rentrée 2024-2025
- ips-lycees-rhone.csv : IPS des 115 lycées du Rhône, rentrée 2024-2025 

Ces 3 fichiers ont comme clé commune : le code UAI présent dans les 2 fichiers ips, et le code identifiant de l'établissement dans l'annuaire.

"""Indicateurs : deux, une ligne chacun"""
- Le seuil à partir duquel un établissement est succeptible d'appartenir au réseau d'éducation prioritaire.
- L'IPS moyen des collèges du Rhône