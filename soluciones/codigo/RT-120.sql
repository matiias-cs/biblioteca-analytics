WITH apuntes AS (
    SELECT m.*,
           CASE WHEN tipo IN ('Envia','Compra') THEN -soles ELSE soles END AS cambio,
           CASE WHEN tipo='Compra' THEN soles WHEN tipo='Reembolso' THEN -soles ELSE 0 END AS venta
    FROM lab_movimientos AS m
), limites AS (
    SELECT DISTINCT lote AS corte FROM apuntes
), historial AS (
    SELECT l.corte,m.id_pulsera,m.id_mov,m.minuto,
           p.inicial+SUM(m.cambio) OVER (
               PARTITION BY l.corte,m.id_pulsera ORDER BY m.minuto,m.id_mov
               ROWS UNBOUNDED PRECEDING
           ) AS saldo
    FROM limites AS l JOIN apuntes AS m ON m.lote<=l.corte
    JOIN lab_pulseras AS p ON p.id_pulsera=m.id_pulsera
)
SELECT corte AS lote,COUNT(*) AS filas,
       COUNT(DISTINCT CASE WHEN saldo<0 THEN id_pulsera END) AS pulseras_neg,
       SUM(CASE WHEN saldo<0 THEN 1 ELSE 0 END) AS pasos_neg
FROM historial GROUP BY corte ORDER BY corte;
