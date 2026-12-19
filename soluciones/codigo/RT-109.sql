WITH esperadas AS (
    SELECT t.id_tienda,f.fecha
    FROM lab_tiendas AS t CROSS JOIN (SELECT DISTINCT fecha FROM lab_hornadas) AS f
), recibidas AS (
    SELECT id_tienda,fecha FROM lab_hornadas
    WHERE NOT (id_tienda=1 AND fecha='2026-09-07')
    UNION ALL
    SELECT id_tienda,fecha FROM lab_hornadas WHERE id_tienda=2 AND fecha='2026-09-07'
)
SELECT e.id_tienda,e.fecha,COUNT(r.id_tienda) AS copias
FROM esperadas AS e LEFT JOIN recibidas AS r
  ON r.id_tienda=e.id_tienda AND r.fecha=e.fecha
GROUP BY e.id_tienda,e.fecha HAVING COUNT(r.id_tienda)<>1 ORDER BY e.id_tienda,e.fecha;
