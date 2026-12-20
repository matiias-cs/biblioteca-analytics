-- Los días que desaparecieron con el JOIN
-- Grupo 15. Consulta de lectura para SQL Server o PostgreSQL.
WITH diario AS (
    SELECT j.id_club, j.dia, j.reservas,
           COALESCE(a.enviados, 0) AS enviados, COALESCE(a.entregados, 0) AS entregados,
           COALESCE(a.enviados - a.entregados, 0) AS fallidos
    FROM lab_jornadas_pi AS j
    JOIN lab_clubes_pi AS c ON c.id_club = j.id_club
    LEFT JOIN lab_avisos_pi AS a ON a.id_club = j.id_club AND a.dia = j.dia
    WHERE j.dia >= 43 AND c.grupo = 'Piloto'
)
SELECT id_club, COUNT(*) AS jornadas,
       SUM(CASE WHEN reservas = 0 THEN 1 ELSE 0 END) AS sin_reservas,
       SUM(enviados) AS enviados, SUM(entregados) AS entregados, SUM(fallidos) AS fallidos
FROM diario
GROUP BY id_club
ORDER BY id_club;
