-- Un viaje con demasiados peajes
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
), defectuosa AS (
    -- Solo para reproducir el defecto de multiplicación de filas.
    SELECT r.tramo, COUNT(*) AS cruce, SUM(b.flete_cent) AS flete_mal
    FROM lab_recorridos AS r
    LEFT JOIN lab_bultos AS b ON r.id_ruta = b.id_ruta
    LEFT JOIN lab_peajes AS p ON r.id_ruta = p.id_ruta
    GROUP BY r.tramo
)
SELECT v.tramo, d.cruce, d.flete_mal, COUNT(*) AS rutas,
       SUM(v.ingreso) AS ingreso, SUM(v.ingreso - v.costo) AS margen
FROM viajes AS v
JOIN defectuosa AS d ON v.tramo = d.tramo
GROUP BY v.tramo, d.cruce, d.flete_mal
ORDER BY v.tramo;
