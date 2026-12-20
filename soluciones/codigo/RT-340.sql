-- El último céntimo del contrato
-- Grupo 15. Consulta de lectura para SQL Server o PostgreSQL.
WITH lecturas AS (
    SELECT b.*,
        COUNT(*) OVER (PARTITION BY id_envio, codigo) AS copias,
        CASE WHEN unidad IN ('g','kg') THEN
            CAST(CAST(lectura AS DECIMAL(12,3)) *
                CASE WHEN unidad = 'kg' THEN 1000 ELSE 1 END AS INT) - tara_g
        END AS neto_g
    FROM lab_bandejas_ra AS b
), detalle AS (
    SELECT l.*,
        CASE WHEN copias > 1 THEN 'Duplicada'
             WHEN unidad NOT IN ('g','kg') THEN 'Unidad'
             WHEN tara_g IS NULL THEN 'SinTara'
             WHEN neto_g <= 0 THEN 'Peso'
             ELSE 'Aceptada' END AS motivo,
        CASE WHEN copias > 1 THEN 1 ELSE 0 END +
        CASE WHEN unidad NOT IN ('g','kg') THEN 1 ELSE 0 END +
        CASE WHEN tara_g IS NULL THEN 1 ELSE 0 END +
        CASE WHEN neto_g <= 0 THEN 1 ELSE 0 END AS fallos
    FROM lecturas AS l
), productos AS (
    SELECT d.id_envio, d.variedad,
           CAST(d.neto_g AS BIGINT) * t.precio_cent_kg AS numerador
    FROM detalle AS d
    JOIN lab_tarifas_ra AS t ON t.variedad = d.variedad
    WHERE d.motivo = 'Aceptada'
), totales AS (
    SELECT variedad, SUM((numerador + 500) / 1000) AS pago_cent,
           (CAST(SUM(numerador) AS BIGINT) + 500) / 1000 AS global_cent,
           SUM(CASE WHEN numerador % 1000 = 500 THEN 1 ELSE 0 END) AS empates
    FROM productos
    GROUP BY variedad
)
SELECT variedad, pago_cent, global_cent, empates, pago_cent - global_cent AS dif
FROM totales
ORDER BY variedad;
