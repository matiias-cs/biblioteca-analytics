WITH limites AS (
    SELECT r.sala_id, r.dia, r.reserva_id,
           CASE WHEN r.inicio_ta > t.abre THEN r.inicio_ta ELSE t.abre END AS a,
           CASE WHEN r.fin_ta < t.cierra THEN r.fin_ta ELSE t.cierra END AS b
    FROM lab_reservas_ta r JOIN lab_turnos_ta t ON r.sala_id=t.sala_id AND r.dia=t.dia
    WHERE r.vigente=1
), utiles AS (
    SELECT * FROM limites WHERE a < b
), digito AS (
    SELECT n FROM (VALUES (0),(1),(2),(3),(4),(5),(6),(7),(8),(9)) d(n)
), malla AS (
    SELECT t.sala_id,t.dia,t.abre + 10*(10*x.n+y.n) AS minuto
    FROM lab_turnos_ta t CROSS JOIN digito x CROSS JOIN digito y
    WHERE t.abre + 10*(10*x.n+y.n) < t.cierra
), segmentos AS (
    SELECT m.sala_id, m.dia, m.minuto, COUNT(u.reserva_id) AS nivel, 10 AS largo
    FROM malla m LEFT JOIN utiles u ON m.sala_id=u.sala_id AND m.dia=u.dia
         AND m.minuto>=u.a AND m.minuto<u.b
    GROUP BY m.sala_id,m.dia,m.minuto
)
SELECT dia, MAX(nivel) AS pico, SUM(CASE WHEN nivel>=2 THEN largo ELSE 0 END) AS conflicto
FROM segmentos GROUP BY dia ORDER BY dia;
