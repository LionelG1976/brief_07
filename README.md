# Projet
A la demande d'un inspecteur académique du Rhône, cette analyse vise à répondre à la quesetion suivante : <br/> **Quels collèges du Rhône ont un IPS aussi bas que ceux de l'éducation prioritaire, sans en faire partie ?**

L'analyse porte sur les collèges du Rhônes pour la rentrée scolaire **2024-2025**.
L'objectif est d'identifier les établissements, hors éducation prioritaire, dont l'IPS est proche de ceux en REP et REP+.<br>

[Lien tableur de groupe](https://docs.google.com/spreadsheets/d/10yz7WIh6aovLnqRIwkxD5SGl91Njp75PEFW-aFwNBlo/edit?usp=sharing "Lien tableur de groupe")

# Les données
Les fichiers CSV sont à copier dans le dossier `data`.

`data/annuaire-rhone.csv` contient les données des établissements ouverts du Rhône, source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).
Pour les collèges en doublon, une seule ligne par UAI a été gardée soit 11 lignes enlevées.

`data/ips-colleges-rhone.csv` contient les données IPS pour les collèges du Rhone, source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).
Une ligne représente les données IPS pour un collège du Rhône

`data/ips-lycees-rhone.csv` contient les données IPS pour les lycées du Rhone,source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).
Une ligne représente les données IPS pour un lycée du Rhône

# Les tables
| Table | Une ligne | Colonnes | Résultat attendu |
| :--- | :--- | :--- | :--- |
| `etablissements` | un établissement du Rhône (collège ou lycée) | `uai`, `nom_etablissement`, `type_etablissement`, `statut`,`statut_public_prive`, `code_commune`, `nom_commune`, `appartenance_education_prioritaire`, `date_ouverture` | 1 542 lignes <br> Une seule ligne par UAI, 11 lignes enlevées |
| `ips_colleges` | les IPS d'un collège | `uai`, `nom_de_l_etablissement`, `secteur`, `ips`, `ecart_type_de_l_ips`, `ips_national` | 173 lignes |
| `ips_lycees` | les IPS d'un lycée | `uai`, `nom_de_l_etablissement`, `secteur`, `type_de_lycee`, `ips_etab`, `ips_national_legt`, `ips_national_lpo`, `ips_national_lp` | 115 lycées |
| `etablissements_prioritaires` | un établissement REP ou REP+ | `uai`, `label` ("REP" ou "REP+") | 238 lignes |


# Installer
Avec uv :
```powershell
uv venv
uv pip install -r requirements.txt
```
# Lancer
Avec uv :

```powershell
uv run python main.py
```

```powershell

etablissements 1542
ips_colleges 173
ips_lycees 115
etablissements_prioritaires 238
vues 5
Seuil IPS REP max +5% : 97.23
Seuil IPS borne haute : 95.5
```

# Les résultats 
## Indicateurs IPS des collèges de la Région Rhône

| Appartenance EP            |   Nb collèges |   IPS moyen |   IPS max |   IPS min |
|:---------------------------|--------------:|------------:|----------:|----------:|
| REP                        |            17 |        83.9 |      92.6 |      77.8 |
| REP+                       |            16 |        76.3 |      85.2 |      69.1 |
| hors éducation prioritaire |            83 |       109.8 |     147.6 |      79.6 |

Part des collèges publics hors éducation prioritaire sous l'IPS national : **43.4** %


## Le calcul des seuils 

Pour répondre au besoin de notre commanditaire, deux seuils d’IPS ont été définis selon **deux méthodes statistiques** : 

| Méthode | Seuil |
| :--- | :---: |
| IPS maximal des collèges REP/REP+ majoré d'un intervalle de 5 % | **97,23** |
| Calcul d'une borne haute via l'écart interquartile (IQR) | **95,5** |

Tout collège hors réseau prioritaire dont l’IPS se situant sous ce(s) seuil(s) a été retenu.
<br/><br/>

## Les Collèges du Rhône avec un IPS aussi bas que ceux de l'éducation prioritaire sans en faire partie
### Listes des collèges selon les deux seuils calculés 

 **Seuil IPS max REP/ +5% 97.23**

 | Collèges sous le seuil d'IPS   | Commune                  |   IPS |
|:-------------------------------|:-------------------------|------:|
| Collège Paul Vallon            | Givors                   |  79.6 |
| Collège Frédéric Mistral       | Feyzin                   |  89   |
| Collège Boris Vian             | Saint-Priest             |  89.2 |
| Collège Gérard Philipe         | Saint-Priest             |  90.3 |
| Collège La Platière            | Thizy-les-Bourgs         |  90.5 |
| Collège Simone Veil            | Saint-Priest             |  92.1 |
| Collège les Battières          | Lyon                     |  93.3 |
| Collège Jean Macé              | Villeurbanne             |  93.3 |
| Collège Laurent Mourguet       | Écully                   |  93.3 |
| Collège Sainte-Marie           | Cours                    |  94.3 |
| Collège Louis Jouvet           | Villeurbanne             |  94.5 |
| Collège Maurice Utrillo        | Limas                    |  94.7 |
| Collège Émile Zola             | Belleville-en-Beaujolais |  96.2 |
| Collège Claude Bernard         | Villefranche-sur-Saône   |  96.6 |
| Collège Maryse Bastié          | Décines-Charpieu         |  97   |


 **Seuil IPS borne haute 95.5**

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


## Les représentations graphiques 
![Boîtes à moustaches : IPS selon l'appartenance](figures/graphique_moustache.png)
![Diagramme en bâtons : Nb collèges selon la tranche d'IPS](figures/histogramme_tranches_5.png)



# Passations
- 15/12/2026 creation  repo Lionel
- 16/12/2026 passation repo Nathalie
- 17/12/2026 passation repo Louis
- 18/12/2026 passation repo Lionel

