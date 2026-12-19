WITH apuntes AS (
    SELECT m.*,
           CASE WHEN tipo IN ('Envia','Compra') THEN -soles ELSE soles END AS cambio,
           CASE WHEN tipo='Compra' THEN soles WHEN tipo='Reembolso' THEN -soles ELSE 0 END AS venta
    FROM lab_movimientos AS m
), cierre AS (
    SELECT id_pulsera,SUM(cambio) AS cambio,SUM(venta) AS ventas
    FROM apuntes GROUP BY id_pulsera
)
SELECT p.pase, COUNT(*) AS pulseras,COUNT(*)-COUNT(c.id_pulsera) AS sin_uso,
       SUM(p.inicial) AS inicial, COALESCE(SUM(c.ventas),0) AS ventas,
       SUM(p.inicial+COALESCE(c.cambio,0)) AS final
FROM lab_pulseras AS p LEFT JOIN cierre AS c ON c.id_pulsera=p.id_pulsera
GROUP BY p.pase ORDER BY p.pase;
