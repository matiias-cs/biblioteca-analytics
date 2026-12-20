-- La medianoche contada dos veces
-- Grupo 14. Consulta de lectura para SQL Server o PostgreSQL.
WITH movimientos AS (
    SELECT f.dia, m.id_mov, m.id_funcion, m.canal, m.dia_carga, m.entradas, m.importe_cent
    FROM lab_mov_bu AS m
    JOIN lab_funciones_bu AS f ON f.id_funcion = m.id_funcion
), semanas AS (
    SELECT 1 AS inicio UNION ALL SELECT 8 UNION ALL SELECT 15 UNION ALL SELECT 22
), multiplicidad AS (
    -- Variante defectuosa. En la versión corregida, sustituye <= por <.
    SELECT m.id_mov, m.dia, m.entradas, m.importe_cent, COUNT(*) AS copias
    FROM movimientos AS m
    JOIN semanas AS s ON m.dia >= s.inicio AND m.dia <= s.inicio + 7
    GROUP BY m.id_mov, m.dia, m.entradas, m.importe_cent
)
SELECT dia, SUM(copias - 1) AS filas, SUM((copias - 1) * entradas) AS entradas,
       SUM((copias - 1) * importe_cent) AS importe_cent
FROM multiplicidad
WHERE copias > 1
GROUP BY dia
ORDER BY dia;
