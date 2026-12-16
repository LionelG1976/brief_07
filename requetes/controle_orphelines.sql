
SELECT COUNT(*)
FROM etablissements
LEFT JOIN etablissements_prioritaires ON etablissements.uai = etablissements_prioritaires.uai
WHERE etablissements.uai IS NULL