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
), alertas AS (
    SELECT base_id,dia, dia-ROW_NUMBER() OVER(PARTITION BY base_id ORDER BY dia) AS bloque
    FROM saldos WHERE saldo<minimo
), rachas AS (
    SELECT base_id, bloque, COUNT(*) AS largo, MIN(dia) AS inicio
    FROM alertas GROUP BY base_id,bloque
)
SELECT b.base_id,COALESCE(SUM(r.largo),0) AS bajo,COALESCE(MIN(r.inicio),0) AS primera,
       COALESCE(MAX(r.largo),0) AS racha
FROM lab_bases_ro b LEFT JOIN rachas r ON r.base_id=b.base_id
GROUP BY b.base_id ORDER BY b.base_id;
