-- Un almacén para los viajes vacíos
-- Grupo 13. Consulta de lectura para SQL Server o PostgreSQL.
WITH carga AS (
    SELECT id_ruta, SUM(flete_cent) AS ingreso, COUNT(*) AS bultos
    FROM lab_bultos GROUP BY id_ruta
), cobro AS (
    SELECT id_ruta, SUM(peaje_cent) AS peajes
    FROM lab_peajes GROUP BY id_ruta
), viajes AS (
    SELECT r.id_ruta, r.tramo, r.dia, COALESCE(b.ingreso, 0) AS ingreso,
           COALESCE(b.bultos, 0) AS bultos, r.fijo_cent + COALESCE(p.peajes, 0) AS costo
    FROM lab_recorridos AS r
    LEFT JOIN carga AS b ON b.id_ruta = r.id_ruta
    LEFT JOIN cobro AS p ON p.id_ruta = r.id_ruta
)
-- Para la capa de operación puedes exponer una fila por viaje desde la CTE viajes.
SELECT tramo, COUNT(*) AS rutas, SUM(ingreso) AS ingreso,
       SUM(CASE WHEN bultos > 0 THEN costo ELSE 0 END) AS con_carga,
       SUM(CASE WHEN bultos = 0 THEN costo ELSE 0 END) AS sin_carga,
       SUM(ingreso - costo) AS margen
FROM viajes
GROUP BY tramo
ORDER BY tramo;
