-- Responsable : Louis
-- Objectif : Garder les collèges hors éducation prioritaire dont l'IPS est sous le seuil de l'entretien, dans le périmètre choisi
--            Afficher le nom du collège, sa commune et son IPS
--            Trier de l'IPS le plus bas au plus haut
-- Tables : etablissements (une ligne par UAI)
-- Colonnes : nom_etablissement, nom_commune, ips

SELECT nom_etablissement, nom_commune, ips
FROM etablissements e
JOIN ips_colleges ic on e.uai = ic.uai
WHERE e.type_etablissement = "Collège"
AND e.appartenance_education_prioritaire = "hors éducation prioritaire"
AND ips <= :seuil
ORDER BY ips DESC
