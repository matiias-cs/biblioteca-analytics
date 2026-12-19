SELECT s.ruta,COUNT(*) AS viajes
FROM lab_salidas AS s
WHERE s.estado='Realizada' AND EXISTS (
    SELECT 1 FROM lab_conteos AS c WHERE c.id_viaje=s.id_viaje AND c.sin_plaza>0
)
GROUP BY s.ruta ORDER BY s.ruta;

SELECT s.ruta,COUNT(*) AS viajes
FROM lab_salidas AS s
JOIN (SELECT id_viaje FROM lab_conteos WHERE sin_plaza>0 GROUP BY id_viaje) AS c
  ON c.id_viaje=s.id_viaje
WHERE s.estado='Realizada'
GROUP BY s.ruta ORDER BY s.ruta;
