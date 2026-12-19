WITH importes AS (
    SELECT p.cliente, SUM((l.unidades-l.devueltas)*(l.precio-l.descuento)) AS venta
    FROM lab_pedidos p JOIN lab_lineas l ON l.id_pedido=p.id_pedido
    WHERE p.estado='Pagado' GROUP BY p.cliente
), acumulados AS (
    SELECT cliente,venta,ROW_NUMBER() OVER(ORDER BY venta DESC,cliente) AS posicion,
           SUM(venta) OVER(ORDER BY venta DESC,cliente ROWS UNBOUNDED PRECEDING) AS acumulado,
           SUM(venta) OVER() AS ventas_totales
    FROM importes
)
SELECT posicion,cliente,venta,acumulado,ventas_totales
FROM acumulados
WHERE acumulado>=0.6*ventas_totales AND acumulado-venta<0.6*ventas_totales;
