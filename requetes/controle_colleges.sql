-- Responsable : Nathalie 
-- Objectif : contrôler le nb de lignes après la jointure entre collèges et l'annuaire
-- Tables : ips_colleges (une ligne par collège), etablissements (une ligne par UAI)
-- Colonne(s) : uai

SELECT COUNT(*)
FROM ips_colleges
LEFT JOIN etablissements ON ips_colleges.uai = etablissements.uai