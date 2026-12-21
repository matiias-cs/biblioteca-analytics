-- PostgreSQL o SQL Server. Usa primero la carga 18 de tu motor.
WITH primera AS (
    SELECT persona,MIN(dia) AS primero FROM lab_pedidos_tr GROUP BY persona
)
SELECT CONCAT(p.canal_tr,p.brazo) AS grupo,
       SUM(CASE WHEN f.primero BETWEEN 1 AND 7 THEN 1 ELSE 0 END) AS temprana,
       SUM(CASE WHEN f.primero BETWEEN 8 AND 14 THEN 1 ELSE 0 END) AS tardia,
       SUM(CASE WHEN f.primero IS NULL THEN 1 ELSE 0 END) AS no_compran
FROM lab_personas_tr p LEFT JOIN primera f ON p.persona=f.persona
GROUP BY p.canal_tr,p.brazo ORDER BY grupo;
