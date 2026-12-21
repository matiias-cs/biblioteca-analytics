WITH limites AS (
    SELECT r.sala_id, r.dia, r.reserva_id,
           CASE WHEN r.inicio_ta > t.abre THEN r.inicio_ta ELSE t.abre END AS a,
           CASE WHEN r.fin_ta < t.cierra THEN r.fin_ta ELSE t.cierra END AS b
    FROM lab_reservas_ta r JOIN lab_turnos_ta t ON r.sala_id=t.sala_id AND r.dia=t.dia
    WHERE r.vigente=1
), utiles AS (
    SELECT * FROM limites WHERE a < b
), previos AS (
    SELECT *, MAX(b) OVER(PARTITION BY sala_id,dia ORDER BY a,b,reserva_id
                          ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS hasta_antes
    FROM utiles
), etiquetas AS (
    SELECT *, SUM(CASE WHEN hasta_antes IS NULL OR a>hasta_antes THEN 1 ELSE 0 END)
              OVER(PARTITION BY sala_id,dia ORDER BY a,b,reserva_id ROWS UNBOUNDED PRECEDING) AS tramo
    FROM previos
), unidos AS (
    SELECT sala_id, dia, tramo, MAX(b)-MIN(a) AS duracion
    FROM etiquetas GROUP BY sala_id,dia,tramo
)
SELECT s.sala_id, COUNT(u.tramo) AS grupos, COALESCE(SUM(u.duracion),0) AS ocupados
FROM (SELECT DISTINCT sala_id FROM lab_turnos_ta) s LEFT JOIN unidos u ON u.sala_id=s.sala_id
GROUP BY s.sala_id ORDER BY s.sala_id;
