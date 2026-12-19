WITH marcas AS (
    SELECT id_turno, maquina, fecha,
           CASE WHEN piezas-defectos < objetivo THEN 1 ELSE 0 END AS falla
    FROM lab_turnos
), bloques AS (
    SELECT maquina, fecha, falla,
           SUM(1-falla) OVER (PARTITION BY maquina ORDER BY fecha,id_turno
             ROWS UNBOUNDED PRECEDING) AS bloque
    FROM marcas
), rachas AS (
    SELECT maquina, MIN(fecha) AS inicio, MAX(fecha) AS fin, COUNT(*) AS dias
    FROM bloques WHERE falla=1 GROUP BY maquina,bloque
), puestos AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY maquina ORDER BY dias DESC,inicio) AS pos
    FROM rachas
)
SELECT maquina,inicio,fin,dias FROM puestos WHERE pos=1 ORDER BY maquina;
