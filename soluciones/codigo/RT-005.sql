-- Ranking por margen de producto. El reparto corresponde al pedido.
WITH base AS (
    SELECT p.canal, l.categoria,
           SUM((l.unidades-l.devueltas)*(l.precio-l.descuento-l.costo)) AS margen
    FROM lab_pedidos p JOIN lab_lineas l ON l.id_pedido=p.id_pedido
    WHERE p.estado='Pagado' AND p.fecha>='2026-03-01' AND p.fecha<'2026-04-01'
    GROUP BY p.canal, l.categoria
), puestos AS (
    SELECT canal,categoria,margen,
           ROW_NUMBER() OVER (PARTITION BY canal ORDER BY margen DESC,categoria) AS puesto
    FROM base
)
SELECT canal,puesto,categoria,margen
FROM puestos WHERE puesto<=2 ORDER BY canal,puesto;
