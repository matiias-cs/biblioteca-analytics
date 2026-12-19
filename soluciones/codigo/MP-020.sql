WITH apuntes AS (
    SELECT m.*,
           CASE WHEN tipo IN ('Envia','Compra') THEN -soles ELSE soles END AS cambio,
           CASE WHEN tipo='Compra' THEN soles WHEN tipo='Reembolso' THEN -soles ELSE 0 END AS venta
    FROM lab_movimientos AS m
), historial AS (
    SELECT m.id_pulsera,m.minuto,m.id_mov,m.cambio,m.venta,
           p.inicial+SUM(m.cambio) OVER (
             PARTITION BY m.id_pulsera ORDER BY m.minuto,m.id_mov ROWS UNBOUNDED PRECEDING
           ) AS saldo
    FROM apuntes m JOIN lab_pulseras p ON p.id_pulsera=m.id_pulsera
), resultado AS (
    SELECT id_pulsera,MIN(saldo) AS menor,SUM(venta) AS venta,SUM(cambio) AS cambio
    FROM historial GROUP BY id_pulsera
)
SELECT p.id_pulsera,p.pase,p.inicial,COALESCE(r.venta,0) AS venta,
       p.inicial+COALESCE(r.cambio,0) AS saldo,
       CASE WHEN r.menor<p.inicial THEN r.menor ELSE p.inicial END AS minimo
FROM lab_pulseras p LEFT JOIN resultado r ON r.id_pulsera=p.id_pulsera
ORDER BY p.id_pulsera;
