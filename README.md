# Projet
L'objectif est de définir la liste des collèges du Rhône qui ont un IPS aussi bas que ceux classés en réseau l'éducation prioritaire, mais qui n'en font pas partie.

# Les données
Les données sont à copier dans le dossier /data.

data/annuaire-rhone.csv contient les données des établissements ouverts du Rhône, contenant 1 553 lignes.

data/ips-colleges-rhone.csv contient les données IPS pour les collèges du Rhone, source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).
Une ligne représente les données IPS pour un collège du Rhone

data/ips-lycees-rhone.csv contient les données IPS pour les lycées du Rhone,source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).
Une ligne représente les données IPS pour un lycée du Rhone

# Les tables
| Table | Une ligne | Colonnes | Résultat attendu |
| :--- | :--- | :--- | :--- |
| etablissements_prioritaires | un établissement REP ou REP+ | uai et label ("REP" ou "REP+") | 238 lignes |

# Installer
Avec uv :
uv venv
uv pip install -r .\requirements.txt

# Les résultats



# Passation

- 16/12/20206 passation repo Nathalie