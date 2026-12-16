
### La fiche des indicateurs

| | |
| :--- | :--- |
| **Objectif** | La définition du seuil et l'IPS permettront d'identifier les collèges avec des IPS considérés comme bas, mais qui ne sont pas classés, actuellement REP ou REP+. |
| **Définition** | La population étudiée : les 173 collèges de la Région Rhône à la rentrée 2024-2025. |
| **Formule** | <u>A FAIRE</u> le numérateur, le dénominateur (ou toute autre formule si ce n'est pas une fraction), l'unité |
| **Données** | **`annuaire-rhone.csv`** (1 553 lignes) :<br>• un établissement ouvert du Rhône, ou un de ses sites<br>• colonnes utilisées : `identifiant_de_l_etablissement`, `nom_etablissement`, `type_etablissement`, `statut_public_prive`, `code_commune`, `nom_commune`, `appartenance_education_prioritaire`<br><br>**`ips-colleges-rhone.csv`** (173 lignes) :<br>• un collège du Rhône à la rentrée 2024-2025<br>• colonnes utilisées : `uai`, `secteur`, `ips`, `ecart_type_de_l_ips`, `ips_national`<br><br>**`ips-lycees-rhone.csv`** (115 lignes) :<br>• un lycée du Rhône à la rentrée 2024-2025<br>• colonnes utilisées : `uai`, `secteur`, `type_de_lycee`, `ips_etab`, `ips_national_legt`, `ips_national_lpo`, `ips_national_lp` |
| **Source** | Direction de l'Evaluation, de la Prospective et de la Performance (DEPP) ; Fichiers CSV exportés de data.education.gouv.fr ; accès : libre ; licence : Licence Ouverte 2.0 |
| **Données manquantes** | <u>A COMPLETER</u><br>• Dans l'annuaire : 59 collèges et 40 lycées n'ont pas d'IPS.<br>• Dans le fichier IPS collèges : 11 établissements n'ont pas de valeur d'IPS renseignée, nous avons fait le choix de les écarter pour l'analyse. |
| **Données personnelles ?** | Les fichiers ne contiennent pas de données personnelles identifiantes (données agrégées par établissement). |