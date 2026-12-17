--- Calcul indicateur 
--- IPS national  :  106.1

SELECT appartenance_education_prioritaire,
        COUNT(*) AS nb_colleges,
        ROUND(AVG(ips),1) AS ips_moyen,
        MAX(ips) AS ips_max,
        MIN(ips) AS ips_min
        -- AVG(ips) AS part WHERE ips <= 109.1
FROM ips_colleges
JOIN etablissements ON ips_colleges.uai = etablissements.uai
WHERE secteur = "public"
GROUP BY appartenance_education_prioritaire
