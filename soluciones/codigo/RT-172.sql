WITH movimientos AS (
    SELECT id_visita,COUNT(*) AS filas,COUNT(DISTINCT minuto) AS minutos
    FROM lab_opiniones GROUP BY id_visita
)
SELECT v.sala,COUNT(*) AS visitas,
       SUM(CASE WHEN m.filas IS NULL THEN 1 ELSE 0 END) AS ausentes,
       SUM(CASE WHEN m.filas>1 THEN 1 ELSE 0 END) AS varias,
       SUM(CASE WHEN m.filas>m.minutos THEN 1 ELSE 0 END) AS empates
FROM lab_visitas v LEFT JOIN movimientos m ON v.id_visita=m.id_visita
GROUP BY v.sala ORDER BY v.sala;
