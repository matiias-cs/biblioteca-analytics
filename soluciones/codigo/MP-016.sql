WITH franjas AS (
    SELECT s.ruta,s.hora,SUM(c.sin_plaza) AS rechazos
    FROM lab_salidas AS s JOIN lab_conteos AS c ON c.id_viaje=s.id_viaje
    WHERE s.estado='Realizada' GROUP BY s.ruta,s.hora
), opciones AS (
    SELECT a.ruta AS ruta_a,a.hora AS hora_a,b.ruta AS ruta_b,b.hora AS hora_b,
           a.rechazos + b.rechazos AS cobertura
    FROM franjas AS a JOIN franjas AS b ON a.ruta<b.ruta AND a.hora<>b.hora
), ranking AS (
    SELECT *,DENSE_RANK() OVER (ORDER BY cobertura DESC) AS puesto FROM opciones
)
SELECT ruta_a,hora_a,ruta_b,hora_b,cobertura,puesto
FROM ranking ORDER BY puesto,ruta_a,hora_a,ruta_b,hora_b;
