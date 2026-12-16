
-- Responsable : Lionel
-- Objectif : trouver les collèges sans IPS 
-- Tables : ips_colleges (une ligne par collège), etablissements (une ligne par UAI)
-- Colonnes : nom, nom_commune, le statut et la date d'ouverture
-- SELECT nom_etablissement, nom_commune, statut_public_prive, date_ouverture

SELECT nom_etablissement, nom_commune, statut_public_prive, date_ouverture
FROM etablissements
LEFT JOIN ips_colleges ON etablissements.uai = ips_colleges.uai
WHERE type_etablissement = "Collège" AND ips_colleges.uai IS NULL 