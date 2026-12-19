WITH orden AS (
    SELECT o.*, ROW_NUMBER() OVER (
        PARTITION BY id_visita ORDER BY minuto DESC, id_opinion DESC
    ) AS pos
    FROM lab_opiniones o
), foto AS (
    SELECT v.*, o.estado, o.nota,
           CASE WHEN o.estado='Enviada' THEN 1 ELSE 0 END AS valida,
           CASE WHEN o.nota>=4 THEN 1 ELSE 0 END AS alta
    FROM lab_visitas v LEFT JOIN orden o
        ON v.id_visita=o.id_visita AND o.pos=1
)
SELECT fase,COUNT(*) AS visitas,SUM(valida) AS validas,SUM(alta) AS altas,
       SUM(CASE WHEN estado='Retirada' THEN 1 ELSE 0 END) AS retiradas,
       SUM(CASE WHEN estado IS NULL THEN 1 ELSE 0 END) AS ausentes
FROM foto GROUP BY fase ORDER BY fase;
