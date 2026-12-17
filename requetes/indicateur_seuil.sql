-- Responsable : Louis
-- Objectif : Calcul du seuil d'IPS sous lequel un collège est susceptible de devenir un collège REP/REP+
-- Tables : etablissements (une ligne par UAI)
-- Colonnes : nom_etablissement, nom_commune, ips

SELECT max(ips) * 1.05 as seuil
FROM etablissements e
JOIN ips_colleges ic on e.uai = ic.uai
WHERE e.appartenance_education_prioritaire = "REP" or e.appartenance_education_prioritaire = "REP+"