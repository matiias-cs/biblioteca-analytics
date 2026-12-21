-- PostgreSQL o SQL Server. Usa primero la carga 18 de tu motor.
WITH sucesion AS (
    SELECT dia,ROW_NUMBER() OVER(PARTITION BY persona ORDER BY dia,pedido_tr) AS posicion
    FROM lab_pedidos_tr
), diarias AS (
    SELECT dia,COUNT(*) AS pedidos,SUM(CASE WHEN posicion=1 THEN 1 ELSE 0 END) AS nueva
    FROM sucesion GROUP BY dia
)
SELECT dia,pedidos,nueva,pedidos-nueva AS recompra,
       SUM(nueva) OVER(ORDER BY dia ROWS UNBOUNDED PRECEDING) AS acum
FROM diarias ORDER BY dia;
