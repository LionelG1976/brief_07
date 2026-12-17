DROP VIEW IF EXISTS ips_sous_national;
DROP VIEW IF EXISTS colleges_hors_rep;
DROP VIEW IF EXISTS part_colleges;
DROP VIEW IF EXISTS indicateurs_ips;
DROP VIEW IF EXISTS seuil_borne_haute; 

CREATE VIEW ips_sous_national AS
SELECT COUNT(*) AS nb_colleges_sous_ips_nat
FROM ips_colleges
JOIN etablissements ON ips_colleges.uai = etablissements.uai
WHERE etablissements.statut_public_prive = "public"
AND etablissements.appartenance_education_prioritaire = "hors éducation prioritaire"
AND ips_colleges.ips < ips_colleges.ips_national;

CREATE VIEW colleges_hors_rep AS
SELECT COUNT(*) AS nb_colleges_hors_rep
FROM ips_colleges
JOIN etablissements ON ips_colleges.uai = etablissements.uai
WHERE etablissements.statut_public_prive = "public"
AND etablissements.appartenance_education_prioritaire = "hors éducation prioritaire";

-- Règle métier : je veux calculer part des collèges publics hors éducation prioritaire sous l'IPS national
-- Pourquoi une vue : eviter de réécrire les jointures et les filtres
CREATE VIEW part_colleges AS
SELECT ROUND((nb_colleges_sous_ips_nat * 100.0) / nb_colleges_hors_rep, 1) AS part
FROM ips_sous_national, colleges_hors_rep;

-- Règle métier : je veux calculer l'indicateur IPS moyen des collèges publics selon l'éducation prioritaire
-- Pourquoi une vue : eviter de réécrire les jointures et les calculs
CREATE VIEW indicateurs_ips AS
SELECT appartenance_education_prioritaire,
        COUNT(*) AS nb_colleges,
        ROUND(AVG(ips),1) AS ips_moyen,
        MAX(ips) AS ips_max,
        MIN(ips) AS ips_min
FROM ips_colleges
JOIN etablissements ON ips_colleges.uai = etablissements.uai
WHERE secteur = "public"
GROUP BY appartenance_education_prioritaire; 

-- Règle métier : je veux définir un nouveau seuil, selon l'écart type 
-- Pourquoi une vue : pour stocker et avoir un résultat à jour 
CREATE VIEW seuil_borne_haute AS
SELECT c.ips
FROM ips_colleges c
JOIN etablissements e ON c.uai = e.uai
WHERE c.secteur = 'public'
  AND e.appartenance_education_prioritaire IN ('REP', 'REP+')