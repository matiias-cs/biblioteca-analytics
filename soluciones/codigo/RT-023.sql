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
), islas AS (
    SELECT nombre,fecha,hora,
           hora-ROW_NUMBER() OVER(PARTITION BY id_estacion,fecha ORDER BY hora) AS grupo
    FROM validas WHERE bicis=0
)
SELECT nombre,fecha,MIN(hora) AS inicio,MAX(hora) AS fin,COUNT(*) AS muestras
FROM islas GROUP BY nombre,fecha,grupo HAVING COUNT(*)>=3
ORDER BY muestras DESC, fecha,nombre,inicio;
