-- Siete días de verdad
-- Grupo 15. Consulta de lectura para SQL Server o PostgreSQL.
WITH dias AS (
    SELECT j.dia, SUM(j.reservas) AS r, SUM(j.ausencias) AS a
    FROM lab_jornadas_pi AS j
    JOIN lab_clubes_pi AS c ON c.id_club = j.id_club
    WHERE c.grupo = 'Piloto' AND j.dia >= 43
    GROUP BY j.dia
), ventanas AS (
    SELECT dia, LAG(dia, 6) OVER (ORDER BY dia) AS inicio,
           SUM(r) OVER (ORDER BY dia ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS reservas,
           SUM(a) OVER (ORDER BY dia ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS ausencias
    FROM dias
)
-- Para mostrar la tasa añade 100.0 * ausencias / NULLIF(reservas, 0).
-- La primera fila identifica la ventana de mayor demanda.
SELECT dia, reservas, ausencias
FROM ventanas
WHERE dia - inicio = 6
ORDER BY reservas DESC, dia;
