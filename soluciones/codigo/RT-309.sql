-- Que el filtro viaje al origen
-- Grupo 14. Consulta de lectura para SQL Server o PostgreSQL.
-- El filtro se refiere a día de función. Para observar el plan utiliza las herramientas de tu motor.
SELECT m.canal, COUNT(*) AS filas, SUM(m.entradas) AS entradas,
       SUM(m.importe_cent) AS importe_cent
FROM lab_funciones_bu AS f
JOIN lab_mov_bu AS m ON m.id_funcion = f.id_funcion
WHERE f.dia >= 22 AND f.dia < 29
GROUP BY m.canal
ORDER BY m.canal;
