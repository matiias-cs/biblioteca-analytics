WITH por_viaje AS (
    SELECT s.ruta,s.id_viaje,SUM(c.sin_plaza) AS rechazos
    FROM lab_salidas AS s JOIN lab_conteos AS c ON s.id_viaje=c.id_viaje
    WHERE s.estado='Realizada' GROUP BY s.ruta,s.id_viaje
), posiciones AS (
    SELECT ruta,rechazos,
           ROW_NUMBER() OVER (PARTITION BY ruta ORDER BY rechazos,id_viaje) AS pos,
           COUNT(*) OVER (PARTITION BY ruta) AS viajes
    FROM por_viaje
)
SELECT ruta,viajes,rechazos AS p90 FROM posiciones
WHERE pos=(9*viajes+9)/10 ORDER BY ruta;
