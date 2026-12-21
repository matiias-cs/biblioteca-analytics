WITH limites AS (
    SELECT r.sala_id, r.dia, r.reserva_id,
           CASE WHEN r.inicio_ta > t.abre THEN r.inicio_ta ELSE t.abre END AS a,
           CASE WHEN r.fin_ta < t.cierra THEN r.fin_ta ELSE t.cierra END AS b
    FROM lab_reservas_ta r JOIN lab_turnos_ta t ON r.sala_id=t.sala_id AND r.dia=t.dia
    WHERE r.vigente=1
), utiles AS (
    SELECT * FROM limites WHERE a < b
), choques AS (
    SELECT x.sala_id, x.dia, x.reserva_id AS primera, y.reserva_id AS segunda,
           CASE WHEN x.a>y.a THEN x.a ELSE y.a END AS desde_min,
           CASE WHEN x.b<y.b THEN x.b ELSE y.b END AS hasta_min
    FROM utiles x JOIN utiles y ON x.sala_id=y.sala_id AND x.dia=y.dia
         AND x.reserva_id<y.reserva_id AND x.a<y.b AND y.a<x.b
)
-- Para recepción sustituye la consulta final por
-- SELECT *, hasta_min-desde_min AS minutos FROM choques ORDER BY sala_id, dia, primera;
SELECT s.sala_id, COUNT(c.primera) AS pares
FROM (SELECT DISTINCT sala_id FROM lab_turnos_ta) s LEFT JOIN choques c ON c.sala_id=s.sala_id
GROUP BY s.sala_id ORDER BY s.sala_id;
