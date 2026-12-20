-- La cola de revisión necesita un solo motivo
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
)
SELECT motivo, COUNT(*) AS filas, COUNT(DISTINCT id_envio) AS afectados,
       SUM(CASE WHEN fallos >= 2 THEN 1 ELSE 0 END) AS multiples
FROM detalle
GROUP BY motivo
ORDER BY motivo;
