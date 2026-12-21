WITH limites AS (
    SELECT r.sala_id, r.dia, r.reserva_id,
           CASE WHEN r.inicio_ta > t.abre THEN r.inicio_ta ELSE t.abre END AS a,
           CASE WHEN r.fin_ta < t.cierra THEN r.fin_ta ELSE t.cierra END AS b
    FROM lab_reservas_ta r JOIN lab_turnos_ta t ON r.sala_id=t.sala_id AND r.dia=t.dia
    WHERE r.vigente=1
), utiles AS (
    SELECT * FROM limites WHERE a < b
), eventos AS (
    SELECT sala_id, dia, a AS minuto, 1 AS variacion FROM utiles
    UNION ALL SELECT sala_id,dia,b,-1 FROM utiles
    UNION ALL SELECT sala_id,dia,abre,0 FROM lab_turnos_ta
    UNION ALL SELECT sala_id,dia,cierra,0 FROM lab_turnos_ta
), netos AS (
    SELECT sala_id, dia, minuto, SUM(variacion) AS cambio
    FROM eventos GROUP BY sala_id, dia, minuto
), segmentos AS (
    SELECT sala_id, dia, minuto,
           LEAD(minuto) OVER(PARTITION BY sala_id,dia ORDER BY minuto)-minuto AS largo,
           SUM(cambio) OVER(PARTITION BY sala_id,dia ORDER BY minuto ROWS UNBOUNDED PRECEDING) AS nivel
    FROM netos
), por_turno AS (
    SELECT sala_id,dia,
           SUM(COALESCE(largo,0)*nivel) AS reservados,
           SUM(CASE WHEN nivel>=1 THEN largo ELSE 0 END) AS ocupados,
           SUM(CASE WHEN nivel>=2 THEN largo ELSE 0 END) AS conflicto,
           SUM(CASE WHEN nivel>=3 THEN largo ELSE 0 END) AS triple
    FROM segmentos GROUP BY sala_id,dia
)
-- Para cargar el detalle usa SELECT * FROM segmentos WHERE largo>0.
-- Para el modelo usa SELECT * FROM por_turno.
SELECT sala_id,SUM(reservados) AS reservados,SUM(ocupados) AS ocupados,
       SUM(reservados-ocupados) AS exceso,SUM(conflicto) AS conflicto,SUM(triple) AS triple
FROM por_turno GROUP BY sala_id ORDER BY sala_id;
