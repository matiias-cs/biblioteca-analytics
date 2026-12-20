-- Un almacén para cerrar la liquidación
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
), pago AS (
    SELECT id_envio, COUNT(*) AS aceptadas, SUM((numerador + 500) / 1000) AS bruto
    FROM productos
    GROUP BY id_envio
), cantidades AS (
    SELECT id_envio, COUNT(*) AS n
    FROM detalle
    GROUP BY id_envio
), liquidaciones AS (
    SELECT e.id_finca, e.id_envio, e.lote, COALESCE(c.n, 0) AS bandejas,
           COALESCE(p.aceptadas, 0) AS aceptadas, COALESCE(p.bruto, 0) AS pago_cent,
           CASE WHEN p.aceptadas > 0 THEN f.cargo_cent ELSE 0 END AS cargo
    FROM lab_envios_ra AS e
    JOIN lab_fincas_ra AS f ON f.id_finca = e.id_finca
    LEFT JOIN pago AS p ON p.id_envio = e.id_envio
    LEFT JOIN cantidades AS c ON c.id_envio = e.id_envio
)
SELECT id_finca, COUNT(*) AS envios, SUM(bandejas) AS bandejas,
       SUM(aceptadas) AS aceptadas, SUM(pago_cent) AS pago_cent,
       SUM(cargo) AS cargos, SUM(pago_cent - cargo) AS saldo
FROM liquidaciones
GROUP BY id_finca
ORDER BY id_finca;
