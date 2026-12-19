-- Las dos consultas de cobertura deben devolver cero filas.
SELECT pareja
FROM lab_tiendas
GROUP BY pareja
HAVING COUNT(*)<>2 OR COUNT(DISTINCT grupo)<>2 OR COUNT(DISTINCT zona)<>1;

WITH etapas AS (
    SELECT 'Antes' AS etapa UNION ALL SELECT 'Durante'
)
SELECT t.id_tienda,e.etapa
FROM lab_tiendas AS t CROSS JOIN etapas AS e
LEFT JOIN lab_hornadas AS h ON t.id_tienda=h.id_tienda AND e.etapa=h.etapa
GROUP BY t.id_tienda,e.etapa
HAVING COUNT(h.fecha)<>28 OR COUNT(DISTINCT h.fecha)<>28;

WITH dias AS (
    SELECT t.id_tienda,t.pareja,t.zona,t.grupo,h.etapa,h.fecha,h.rebaja,
           h.producidas-h.tempranas-h.finales AS merma,
           5*h.tempranas+(5-2*h.rebaja)*h.finales-2*h.producidas
             -(h.producidas-h.tempranas-h.finales)
             -CASE WHEN t.grupo='Piloto' AND h.etapa='Durante' THEN 8 ELSE 0 END AS aporte
    FROM lab_hornadas AS h JOIN lab_tiendas AS t ON h.id_tienda=t.id_tienda
), cambios AS (
    SELECT pareja,zona,grupo,
           SUM(CASE WHEN etapa='Durante' THEN aporte ELSE -aporte END) AS dif_aporte,
           SUM(CASE WHEN etapa='Durante' THEN merma ELSE -merma END) AS dif_merma
    FROM dias GROUP BY pareja,zona,grupo
), pares AS (
    SELECT pareja,zona,
           SUM(CASE WHEN grupo='Piloto' THEN dif_aporte ELSE -dif_aporte END) AS aporte,
           SUM(CASE WHEN grupo='Piloto' THEN dif_merma ELSE -dif_merma END) AS merma
    FROM cambios GROUP BY pareja,zona
)
SELECT pareja,aporte,merma FROM pares ORDER BY pareja;
