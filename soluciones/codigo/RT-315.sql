-- La marquesina de las tres mejores
-- Grupo 14. Consulta de lectura para SQL Server o PostgreSQL.
WITH taquilla AS (
    SELECT id_funcion, SUM(entradas) AS entradas, SUM(importe_cent) AS ingreso
    FROM lab_mov_bu
    GROUP BY id_funcion
), funciones AS (
    SELECT f.id_funcion, f.dia, s.sala, s.aforo, COALESCE(t.entradas, 0) AS entradas,
           COALESCE(t.ingreso, 0) - s.fijo_cent AS margen
    FROM lab_funciones_bu AS f
    JOIN lab_salas_bu AS s ON s.id_sala = f.id_sala
    LEFT JOIN taquilla AS t ON f.id_funcion = t.id_funcion
), posiciones AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY sala ORDER BY margen DESC, id_funcion) AS puesto
    FROM funciones
)
SELECT sala, MAX(CASE WHEN puesto = 1 THEN id_funcion END) AS id_funcion,
       SUM(entradas) AS entradas3, SUM(margen) AS margen3
FROM posiciones
WHERE puesto <= 3
GROUP BY sala
ORDER BY sala;
