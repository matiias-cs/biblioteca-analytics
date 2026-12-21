-- PostgreSQL o SQL Server. Usa primero la carga 18 de tu motor.
-- Una cabecera por viaje frente a una fila por cada recibo.
WITH real_por_origen AS (
    SELECT origen_ro, COUNT(*) AS viajes, SUM(flete_cent) AS flete_cent
    FROM lab_viajes_ro GROUP BY origen_ro
), cruce_sin_agrupar AS (
    SELECT v.origen_ro, SUM(v.flete_cent) AS ingenuo
    FROM lab_viajes_ro v
    JOIN lab_recibos_ro r ON r.viaje = v.viaje
    GROUP BY v.origen_ro
)
SELECT a.origen_ro, a.viajes, a.flete_cent, b.ingenuo, b.ingenuo-a.flete_cent AS exceso
FROM real_por_origen a JOIN cruce_sin_agrupar b ON b.origen_ro = a.origen_ro
ORDER BY a.origen_ro;
-- Si también necesitas las cantidades, une a viajes una sola fila por viaje:
-- SELECT viaje, SUM(recibidas) AS unidades FROM lab_recibos_ro GROUP BY viaje;
