WITH tramos AS (
  SELECT s.id_viaje,s.ruta,s.fecha,s.hora,s.plazas,c.parada,c.km_tramo,c.suben,c.sin_plaza,
    SUM(c.suben-c.bajan) OVER (
      PARTITION BY s.id_viaje ORDER BY c.parada ROWS UNBOUNDED PRECEDING
    ) AS bordo
  FROM lab_salidas AS s
  JOIN lab_conteos AS c ON c.id_viaje=s.id_viaje
  WHERE s.estado='Realizada'
)
SELECT ruta,
    SUM(CASE WHEN km_tramo>0 AND bordo=plazas THEN 1 ELSE 0 END) AS llenos,
    SUM(CASE WHEN sin_plaza>0 THEN 1 ELSE 0 END) AS con_rechazo,
    SUM(sin_plaza) AS rechazos
FROM tramos GROUP BY ruta ORDER BY ruta;
