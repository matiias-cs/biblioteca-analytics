-- SQL Server y PostgreSQL. Cantidades monetarias en soles.
WITH detalle AS (
    SELECT id_pedido,
           SUM((unidades-devueltas)*(precio-descuento)) AS neto,
           SUM((unidades-devueltas)*(precio-descuento-costo)) AS margen
    FROM lab_lineas
    GROUP BY id_pedido
), mensual AS (
    SELECT CASE WHEN p.fecha < '2026-02-01' THEN 1
                WHEN p.fecha < '2026-03-01' THEN 2 ELSE 3 END AS mes,
           d.neto, d.margen, p.envio
    FROM lab_pedidos AS p
    JOIN detalle AS d ON p.id_pedido=d.id_pedido
    WHERE p.estado='Pagado' AND p.fecha>='2026-01-01' AND p.fecha<'2026-04-01'
)
SELECT mes, COUNT(*) AS pedidos, SUM(neto) AS ventas,
       SUM(margen) AS margen, SUM(envio) AS reparto,
       SUM(margen-envio) AS contribucion
FROM mensual
GROUP BY mes ORDER BY mes;
