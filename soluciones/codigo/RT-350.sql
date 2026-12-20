-- Una alerta por club sin perder empates
-- Grupo 15. Consulta de lectura para SQL Server o PostgreSQL.
WITH diario AS (
    SELECT j.id_club, j.dia, j.reservas,
           COALESCE(a.enviados, 0) AS enviados, COALESCE(a.entregados, 0) AS entregados,
           COALESCE(a.enviados - a.entregados, 0) AS fallidos
    FROM lab_jornadas_pi AS j
    JOIN lab_clubes_pi AS c ON c.id_club = j.id_club
    LEFT JOIN lab_avisos_pi AS a ON a.id_club = j.id_club AND a.dia = j.dia
    WHERE j.dia >= 43 AND c.grupo = 'Piloto'
), ordenadas AS (
    SELECT diario.*, ROW_NUMBER() OVER (
        PARTITION BY id_club ORDER BY fallidos DESC, enviados DESC, dia ASC
    ) AS posicion
    FROM diario
)
SELECT id_club, dia, enviados, fallidos
FROM ordenadas
WHERE posicion = 1
ORDER BY id_club;
