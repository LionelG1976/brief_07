# Projet
L'objectif est de définir la liste des collèges du Rhône qui ont un IPS aussi bas que ceux classés en réseau l'éducation prioritaire, mais qui n'en font pas partie.

# Les données
Les données sont à copier dans le dossier `/data`.

`data/annuaire-rhone.csv` contient les données des établissements ouverts du Rhône.

`data/ips-colleges-rhone.csv` contient les données IPS pour les collèges du Rhone, source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).
Une ligne représente les données IPS pour un collège du Rhône

`data/ips-lycees-rhone.csv` contient les données IPS pour les lycées du Rhone,source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).
Une ligne représente les données IPS pour un lycée du Rhône

# Les tables
| Table | Une ligne | Colonnes | Résultat attendu |
| :--- | :--- | :--- | :--- |
| `etablissements` | un établissement du Rhône (collège ou lycée) | `uai`, `nom_etablissement`, `type_etablissement`, `statut_public_prive`, `code_commune`, `nom_commune`, `appartenance_education_prioritaire`, `date_ouverture` | 1 542 lignes |
| `ips_colleges` | les IPS d'un collège | `uai`, `nom_de_l_etablissement`, `secteur`, `ips`, `ecart_type_de_l_ips`, `ips_national` | 173 lignes |
| `ips_lycees` | les IPS d'un lycée | `uai`, `nom_de_l_etablissement`, `secteur`, `type_de_lycee`, `ips_etab`, `ips_national_legt`, `ips_national_lpo`, `ips_national_lp` | 115 lycées |
| `etablissements_prioritaires` | un établissement REP ou REP+ | `uai`, `label` ("REP" ou "REP+") | 238 lignes |

# Installer

```powershell
uv venv
uv pip install -r requirements.txt
uv run python main.py
```

# Les résultats



# Passation

- 16/12/20206 passation repo Nathalie