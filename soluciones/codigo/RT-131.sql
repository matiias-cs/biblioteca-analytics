WITH dig AS (
    SELECT 0 AS n UNION ALL SELECT 1 UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4
    UNION ALL SELECT 5 UNION ALL SELECT 6 UNION ALL SELECT 7 UNION ALL SELECT 8 UNION ALL SELECT 9
), reloj AS (
    SELECT 100*a.n+10*b.n+c.n AS minuto FROM dig a CROSS JOIN dig b CROSS JOIN dig c WHERE a.n<6
), venta AS (
    SELECT minuto,SUM(soles) AS bruto FROM lab_movimientos WHERE tipo='Compra' GROUP BY minuto
), serie AS (
    SELECT r.minuto,SUM(COALESCE(v.bruto,0)) OVER (
        ORDER BY r.minuto ROWS BETWEEN 14 PRECEDING AND CURRENT ROW
    ) AS bruto FROM reloj AS r LEFT JOIN venta AS v ON v.minuto=r.minuto
)
SELECT minuto-14 AS inicio,minuto AS fin,bruto FROM serie
WHERE minuto>=14 AND bruto=(SELECT MAX(bruto) FROM serie WHERE minuto>=14)
ORDER BY inicio;
