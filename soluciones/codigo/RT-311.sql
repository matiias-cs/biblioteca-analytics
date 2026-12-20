-- El aforo se multiplicó en el almacén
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
), repetido AS (
    -- Reproduce el fallo solo para la auditoría.
    SELECT s.sala, SUM(s.aforo) AS error_aforo
    FROM lab_funciones_bu AS f
    JOIN lab_salas_bu AS s ON s.id_sala = f.id_sala
    LEFT JOIN lab_mov_bu AS m ON m.id_funcion = f.id_funcion
    GROUP BY s.sala
)
SELECT f.sala, r.error_aforo, SUM(f.aforo) AS aforo, SUM(f.entradas) AS entradas,
       SUM(f.margen) AS margen
FROM funciones AS f
JOIN repetido AS r ON r.sala = f.sala
GROUP BY f.sala, r.error_aforo
ORDER BY f.sala;
