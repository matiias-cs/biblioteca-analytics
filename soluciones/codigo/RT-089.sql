-- Ejemplo local con estadisticas simuladas de ejecuciones correctas.
WITH muestra AS (
    SELECT 'A' AS plan_id, 90 AS ejecuciones, 10000 AS duracion_us
    UNION ALL SELECT 'A',10,90000
    UNION ALL SELECT 'B',50,22000
    UNION ALL SELECT 'B',50,24000
)
SELECT plan_id,SUM(ejecuciones) AS ejecuciones,
       SUM(1.0*ejecuciones*duracion_us)/NULLIF(SUM(ejecuciones),0)/1000.0 AS media_ms
FROM muestra GROUP BY plan_id ORDER BY plan_id;
