WITH conteo AS (
    SELECT t.id_trabajo, t.servicio, t.fecha, t.minutos, t.cobrado_cent,
           COUNT(p.id_tarifa) AS candidatas, MIN(p.centimos_min) AS tarifa_aux
    FROM lab_trabajos t
    LEFT JOIN lab_tarifas p ON p.servicio=t.servicio AND t.fecha>=p.desde
        AND (p.hasta IS NULL OR t.fecha<p.hasta)
    GROUP BY t.id_trabajo,t.servicio,t.fecha,t.minutos,t.cobrado_cent
), revision AS (
    SELECT *,CASE WHEN candidatas=1 THEN cobrado_cent-minutos*tarifa_aux END AS delta
    FROM conteo
)
SELECT servicio,
    SUM(CASE WHEN candidatas=0 THEN 1 ELSE 0 END) AS sin_tarifa,
    SUM(CASE WHEN candidatas>1 THEN 1 ELSE 0 END) AS ambiguos,
    SUM(CASE WHEN delta>0 THEN delta ELSE 0 END) AS exceso_cent,
    SUM(CASE WHEN delta<0 THEN -delta ELSE 0 END) AS defecto_cent,
    SUM(ABS(delta)) AS absoluto_cent, SUM(delta) AS neto_cent
FROM revision GROUP BY servicio ORDER BY servicio;
