WITH unicas AS (
    SELECT DISTINCT id_estacion,fecha,hora,revision,bicis FROM lab_lecturas
), versiones AS (
    SELECT *,ROW_NUMBER() OVER(
        PARTITION BY id_estacion,fecha,hora ORDER BY revision DESC
    ) AS prioridad FROM unicas
), validas AS (
    SELECT v.id_estacion,v.fecha,v.hora,v.bicis,e.nombre,e.capacidad
    FROM versiones v JOIN lab_estaciones e ON v.id_estacion=e.id_estacion
    WHERE v.prioridad=1 AND v.bicis BETWEEN 0 AND e.capacidad
)
SELECT a.fecha,a.hora,a.bicis AS bicis_campus,b.bicis AS bicis_terminal
FROM validas a JOIN validas b ON a.fecha=b.fecha AND a.hora=b.hora
WHERE a.id_estacion=1 AND b.id_estacion=4 AND a.hora BETWEEN 6 AND 9
  AND a.bicis=0 AND b.bicis=b.capacidad
ORDER BY a.fecha,a.hora;
