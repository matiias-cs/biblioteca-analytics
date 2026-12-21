-- RT-458 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
WITH periodos AS (
    SELECT 1 AS mes UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4
    UNION ALL SELECT 5 UNION ALL SELECT 6 UNION ALL SELECT 7 UNION ALL SELECT 8
), esperado AS (
    SELECT p.mes,COUNT(*) AS esperadas FROM periodos p
    JOIN lab_cuentas_co c ON c.alta<=p.mes GROUP BY p.mes
), control AS (
    SELECT mes,COUNT(*) AS filas,
           SUM(CASE WHEN activas<0 OR activas>plazas OR activas IS NULL THEN 1 ELSE 0 END) AS errores
    FROM lab_meses_co GROUP BY mes
)
SELECT e.mes,COALESCE(c.filas,0) AS filas,COALESCE(c.errores,0) AS errores,e.esperadas
FROM esperado e LEFT JOIN control c ON c.mes=e.mes ORDER BY e.mes;
