-- GoogleSQL. Sustituye proyecto y conjunto por los de tu entorno de prueba.
SELECT ruta, COUNT(*) AS programadas,
       COUNTIF(estado = 'Realizada') AS realizadas,
       COUNTIF(estado = 'Cancelada') AS canceladas
FROM `proyecto.conjunto.salidas`
GROUP BY ruta
ORDER BY ruta;
