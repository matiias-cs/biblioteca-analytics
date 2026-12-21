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
)
-- Para inspeccionar la malla, reemplaza la consulta final por SELECT * FROM saldos.
SELECT base_id, SUM(salen) AS salen, SUM(entran) AS entran,
       SUM(CASE WHEN salen=0 AND entran=0 THEN 1 ELSE 0 END) AS quieto,
       MAX(CASE WHEN dia=21 THEN saldo END) AS final
FROM saldos GROUP BY base_id ORDER BY base_id;
