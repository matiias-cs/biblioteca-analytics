WITH compras AS (
    SELECT id_pulsera,id_mov,minuto,
       LAG(minuto) OVER (PARTITION BY id_pulsera ORDER BY minuto,id_mov) AS anterior
    FROM lab_movimientos WHERE tipo='Compra'
), marcas AS (
    SELECT *, CASE WHEN anterior IS NULL OR minuto-anterior>30 THEN 1 ELSE 0 END AS abre
    FROM compras
), grupos AS (
    SELECT *,SUM(abre) OVER (PARTITION BY id_pulsera ORDER BY minuto,id_mov
                            ROWS UNBOUNDED PRECEDING) AS sesion
    FROM marcas
), sesiones AS (
    SELECT id_pulsera,sesion,COUNT(*) AS compras FROM grupos GROUP BY id_pulsera,sesion
)
SELECT p.pase,COUNT(*) AS sesiones,SUM(s.compras) AS compras,
       SUM(CASE WHEN s.compras>=2 THEN 1 ELSE 0 END) AS multiples
FROM sesiones AS s JOIN lab_pulseras AS p ON s.id_pulsera=p.id_pulsera
GROUP BY p.pase ORDER BY p.pase;
