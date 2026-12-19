WITH conteo AS (
    SELECT t.id_trabajo, t.servicio, t.fecha, t.minutos, t.cobrado_cent,
           COUNT(p.id_tarifa) AS candidatas, MIN(p.centimos_min) AS tarifa_aux
    FROM lab_trabajos t
    LEFT JOIN lab_tarifas p ON p.servicio=t.servicio AND t.fecha>=p.desde
        AND (p.hasta IS NULL OR t.fecha<p.hasta)
    GROUP BY t.id_trabajo,t.servicio,t.fecha,t.minutos,t.cobrado_cent
)
SELECT candidatas,COUNT(*) AS trabajos,SUM(cobrado_cent) AS importe_cent
FROM conteo GROUP BY candidatas ORDER BY candidatas;
