-- Los socios que desaparecieron del cobro
-- Grupo 14. Consulta de lectura para SQL Server o PostgreSQL.
WITH meses AS (
    SELECT 1 AS mes UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4
    UNION ALL SELECT 5 UNION ALL SELECT 6 UNION ALL SELECT 7 UNION ALL SELECT 8
    UNION ALL SELECT 9 UNION ALL SELECT 10 UNION ALL SELECT 11 UNION ALL SELECT 12
), mensual AS (
    SELECT s.id_socio, s.plan_es, c.mes, p.cuota_sol, COALESCE(u.sesiones, 0) AS sesiones,
           CASE WHEN b.mes_baja = c.mes THEN 0 ELSE 1 END AS presente
    FROM lab_socios_es AS s
    LEFT JOIN lab_bajas_es AS b ON s.id_socio = b.id_socio
    JOIN lab_planes_es AS p ON p.plan_es = s.plan_es
    JOIN meses AS c ON c.mes BETWEEN s.cohorte AND COALESCE(b.mes_baja, 12)
    LEFT JOIN lab_uso_es AS u ON u.id_socio = s.id_socio AND u.mes = c.mes
)
SELECT plan_es, COUNT(*) AS inicios,
       SUM(CASE WHEN sesiones > 0 THEN 1 ELSE 0 END) AS con_uso,
       SUM(CASE WHEN sesiones = 0 THEN 1 ELSE 0 END) AS ceros,
       SUM(cuota_sol) AS facturado,
       SUM(CASE WHEN sesiones = 0 THEN cuota_sol ELSE 0 END) AS omitido
FROM mensual
GROUP BY plan_es
ORDER BY plan_es;
