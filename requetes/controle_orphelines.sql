-- Responsable : Nathalie 
-- Objectif : contrôler que l'on retrouve bien tous les uai de la table établissements_prioritaires dans la table établissements
-- Tables : etablissements_prioritaires (une ligne par collège), etablissements (une ligne par UAI)
-- Colonne(s) : uai

SELECT COUNT(*)
FROM etablissements_prioritaires
LEFT JOIN etablissements ON etablissements_prioritaires.uai = etablissements.uai
WHERE etablissements.uai IS NULL