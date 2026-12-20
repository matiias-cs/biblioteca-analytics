-- Reparar solo los días afectados
-- Grupo 14. Consulta de lectura para SQL Server o PostgreSQL.
WITH movimientos AS (
    SELECT f.dia, m.id_mov, m.id_funcion, m.canal, m.dia_carga, m.entradas, m.importe_cent
    FROM lab_mov_bu AS m
    JOIN lab_funciones_bu AS f ON f.id_funcion = m.id_funcion
), dias_afectados AS (
    SELECT DISTINCT dia FROM movimientos WHERE dia_carga > 28
)
SELECT m.dia, SUM(CASE WHEN dia_carga <= 28 THEN importe_cent ELSE 0 END) AS al28,
       SUM(CASE WHEN dia_carga > 28 THEN importe_cent ELSE 0 END) AS ajuste,
       SUM(importe_cent) AS final
FROM movimientos AS m
JOIN dias_afectados AS a ON m.dia = a.dia
GROUP BY m.dia
ORDER BY m.dia;
