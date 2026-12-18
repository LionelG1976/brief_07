-- Responsable : Louis 
-- Objectif : contrôler le nb de lignes par statut
-- Tables : etablissements (une ligne par UAI)
-- Colonne(s) : statut, nb

SELECT statut, COUNT(*) AS nb
FROM etablissements
GROUP BY statut
ORDER BY nb DESC;
