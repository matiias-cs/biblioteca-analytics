-- ¿Cuántos socios quedan al bajar la persiana?
-- Grupo 14. Consulta de lectura para SQL Server o PostgreSQL.
WITH meses AS (
    SELECT 1 AS mes UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4
    UNION ALL SELECT 5 UNION ALL SELECT 6 UNION ALL SELECT 7 UNION ALL SELECT 8
    UNION ALL SELECT 9 UNION ALL SELECT 10 UNION ALL SELECT 11 UNION ALL SELECT 12
), eventos AS (
    SELECT cohorte AS mes, 1 AS alta, 0 AS baja FROM lab_socios_es
    UNION ALL
    SELECT mes_baja, 0, 1 FROM lab_bajas_es
), flujo AS (
    SELECT c.mes, COALESCE(SUM(e.alta), 0) AS nuevos,
           COALESCE(SUM(e.baja), 0) AS terminan
    FROM meses AS c
    LEFT JOIN eventos AS e ON e.mes = c.mes
    GROUP BY c.mes
), cierres AS (
    SELECT *, SUM(nuevos - terminan) OVER (ORDER BY mes ROWS UNBOUNDED PRECEDING) AS presentes
    FROM flujo
)
SELECT mes, nuevos, presentes + terminan AS inicios, terminan, presentes
FROM cierres
ORDER BY mes;
