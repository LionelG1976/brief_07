-- Responsable : Nathalie 
-- Objectif : contrôler le nb d'uai uniques dans la table etablissements_prioritaires 
-- Tables : etablissements_prioritaires (une ligne par collège REP ou REP+)
-- Colonne(s) : uai

SELECT COUNT(*),
    COUNT(DISTINCT uai)
FROM etablissements_prioritaires 


