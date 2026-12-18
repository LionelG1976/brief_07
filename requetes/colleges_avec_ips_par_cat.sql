-- Responsable : Louis
-- Objectif : Les IPS des collèges par zappartenance
-- Tables : etablissements (une ligne par UAI)
-- Colonnes : ips, appartenance_education_prioritaire 

SELECT ips, appartenance_education_prioritaire 
FROM etablissements e
JOIN ips_colleges ic ON e.uai = ic.uai
WHERE ips IS NOT NULL
AND e.statut = "public"