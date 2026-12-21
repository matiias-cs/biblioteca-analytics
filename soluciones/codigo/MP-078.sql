-- PostgreSQL o SQL Server. Usa primero la carga 18 de tu motor.
WITH movimientos AS (
    -- Conservamos los dos flujos, incluso si un día el cambio neto es cero.
    SELECT origen_ro AS base_id, sale AS dia, enviadas AS salen, 0 AS entran
    FROM lab_viajes_ro
    UNION ALL
    SELECT v.destino_ro, r.llega, 0, r.recibidas
    FROM lab_recibos_ro r JOIN lab_viajes_ro v ON v.viaje = r.viaje
    WHERE r.llega <= 21
), resumen AS (
    SELECT base_id,dia,SUM(salen) AS salen,SUM(entran) AS entran
    FROM movimientos GROUP BY base_id,dia
), malla AS (
    SELECT b.base_id, c.dia, b.inicial, b.minimo,
           COALESCE(r.salen,0) AS salen, COALESCE(r.entran,0) AS entran
    FROM lab_bases_ro b CROSS JOIN lab_cal_ro c
    LEFT JOIN resumen r ON r.base_id=b.base_id AND r.dia=c.dia
), saldos AS (
    SELECT *, inicial + SUM(entran-salen) OVER(
        PARTITION BY base_id ORDER BY dia ROWS UNBOUNDED PRECEDING
    ) AS saldo
    FROM malla
), conciliacion AS (
    SELECT s.dia,s.base_id,s.saldo,c.fisico,c.fisico-s.saldo AS delta
    FROM saldos s JOIN lab_conteos_ro c ON c.dia=s.dia AND c.base_id=s.base_id
)
-- Para importar el detalle sustituye el SELECT final por SELECT * FROM conciliacion.
-- Audita primero que exista una fila por base y fecha de conteo.
-- Para cargar los 126 saldos en Power BI puedes usar SELECT * FROM saldos.
SELECT dia,SUM(saldo) AS saldo,(SELECT SUM(inicial) FROM lab_bases_ro)-SUM(saldo) AS transito,
       SUM(fisico) AS fisico,SUM(delta) AS diferencia
FROM conciliacion GROUP BY dia ORDER BY dia;
