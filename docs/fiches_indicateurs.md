
### La fiche des indicateurs

| Rubrique | Détails |
| :--- | :--- |
| **Objectif** | L'IPS et la définition d'un seuil permettent d'identifier les collèges publics dont l'IPS est considéré comme bas, mais qui ne sont actuellement pas classés en REP ou REP+. |
| **Définition** | **Population étudiée :** 173 collèges du département du Rhône à la rentrée 2024-2025 ayant un IPS renseigné dans la base. |
| **Formules** | **Seuils calculés des collèges publics classés REP ou REP+ :**<br>• **Seuil 1 — IPS REP Maximum +5 % :** `max(ips) * 1.05` *(marge de tolérance de 5 % au-dessus de l'IPS le plus élevé du réseau prioritaire)*.<br>• **Seuil 2 — IPS Borne Haute (critère de Tukey) :** `Q3(ips) + 1.5 * (Q3 - Q1)` *(limite supérieure statistique des établissements en éducation prioritaire)*. |
| **Données** | **`annuaire-rhone.csv`** (1 553 lignes) :<br>• Un établissement ouvert du Rhône, ou un de ses sites.<br>• Colonnes utilisées : `identifiant_de_l_etablissement`, `nom_etablissement`, `type_etablissement`, `statut_public_prive`, `code_commune`, `nom_commune`, `appartenance_education_prioritaire`.<br><br>**`ips-colleges-rhone.csv`** (173 lignes) :<br>• Un collège du Rhône à la rentrée 2024-2025.<br>• Colonnes utilisées : `uai`, `secteur`, `ips`, `ecart_type_de_l_ips`, `ips_national`.<br><br>**`ips-lycees-rhone.csv`** (115 lignes) :<br>• Un lycée du Rhône à la rentrée 2024-2025.<br>• Colonnes utilisées : `uai`, `secteur`, `type_de_lycee`, `ips_etab`, `ips_national_legt`, `ips_national_lpo`, `ips_national_lp`. |
| **Source** | Direction de l'Évaluation, de la Prospective et de la Performance (DEPP)<br>Fichiers CSV exportés de [data.education.gouv.fr](https://education.gouv.fr "data.education.gouv.fr") — Accès libre (Licence Ouverte 2.0). |
| **Données manquantes** | • **Dans l'annuaire :** 59 collèges et 40 lycées n'ont pas d'IPS.<br>• **Dans le fichier IPS collèges :** 11 établissements n'ont pas de valeur d'IPS renseignée ; nous avons fait le choix de les écarter pour l'analyse. |
| **Données personnelles** | Les fichiers ne contiennent pas de données personnelles identifiantes (données agrégées par établissement). |
