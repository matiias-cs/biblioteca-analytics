-- Para revisar el viaje 464, sustituye el SELECT final por la primera consulta comentada.
-- SELECT parada,suben,bordo,plazas FROM tramos WHERE id_viaje=464 ORDER BY parada;
-- Para buscar anomalías en todos los recorridos, usa la segunda en su lugar.
-- SELECT * FROM tramos WHERE bordo<0 OR bordo>plazas OR (parada=7 AND bordo<>0);
WITH tramos AS (
  SELECT s.id_viaje,s.ruta,s.fecha,s.hora,s.plazas,c.parada,c.km_tramo,c.suben,c.sin_plaza,
    SUM(c.suben-c.bajan) OVER (
      PARTITION BY s.id_viaje ORDER BY c.parada ROWS UNBOUNDED PRECEDING
    ) AS bordo
  FROM lab_salidas AS s
  JOIN lab_conteos AS c ON c.id_viaje=s.id_viaje
  WHERE s.estado='Realizada'
), viajes AS (
  SELECT id_viaje,ruta,fecha,hora,plazas,
    SUM(suben) AS abordajes, SUM(sin_plaza) AS rechazos, MAX(bordo) AS pico,
    SUM(bordo*km_tramo) AS pasajero_km, SUM(plazas*km_tramo) AS plaza_km
  FROM tramos GROUP BY id_viaje,ruta,fecha,hora,plazas
)
SELECT ruta, SUM(abordajes) AS abordajes, SUM(rechazos) AS rechazos,
       SUM(pasajero_km) AS pasajero_km,SUM(plaza_km) AS plaza_km
FROM viajes GROUP BY ruta ORDER BY ruta;
