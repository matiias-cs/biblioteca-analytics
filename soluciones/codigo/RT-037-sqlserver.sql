-- SQL Server o Azure SQL Database, en una base de practica. Solo lectura.
WITH cortes AS (
    SELECT CASE WHEN fecha<'20260501' THEN 4 ELSE 5 END AS mes, id_trabajo,cobrado_cent
    FROM lab_trabajos WHERE fecha>='20260401' AND fecha<'20260601'
)
SELECT mes,COUNT(*) AS filas,COUNT(DISTINCT id_trabajo) AS claves,
       SUM(CAST(cobrado_cent AS bigint)) AS total_centimos
FROM cortes GROUP BY mes ORDER BY mes;
