WITH conteo AS (
    SELECT t.id_trabajo, t.servicio, t.fecha, t.minutos, t.cobrado_cent,
           COUNT(p.id_tarifa) AS candidatas, MIN(p.centimos_min) AS tarifa_aux
    FROM lab_trabajos t
    LEFT JOIN lab_tarifas p ON p.servicio=t.servicio AND t.fecha>=p.desde
        AND (p.hasta IS NULL OR t.fecha<p.hasta)
    GROUP BY t.id_trabajo,t.servicio,t.fecha,t.minutos,t.cobrado_cent
)
 , priorizados AS (
    SELECT id_trabajo,fecha,servicio,cobrado_cent-minutos*tarifa_aux AS diferencia_cent,
           ROW_NUMBER() OVER (ORDER BY cobrado_cent-minutos*tarifa_aux DESC,id_trabajo) AS orden
    FROM conteo WHERE candidatas=1 AND cobrado_cent>minutos*tarifa_aux
)
SELECT id_trabajo,fecha,servicio,diferencia_cent FROM priorizados WHERE orden<=20 ORDER BY orden;
