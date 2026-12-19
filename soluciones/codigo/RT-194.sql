WITH retorno AS (
    SELECT id_grupo, COUNT(*) AS reservas, SUM(margen) AS margen, MIN(dia_relativo) AS primero
    FROM lab_regresos
    WHERE estado='Usada' AND dia_relativo BETWEEN 1 AND 14
    GROUP BY id_grupo
), grupos AS (
    SELECT p.*, COALESCE(r.reservas,0) AS reservas, COALESCE(r.margen,0) AS margen,
           CASE WHEN r.primero IS NULL THEN 0 ELSE 1 END AS volvio, r.primero,
           CASE WHEN p.oferta='Pista' THEN 4 ELSE 0 END AS coste
    FROM lab_partidas p LEFT JOIN retorno r ON p.id_grupo=r.id_grupo
)
SELECT oferta, COUNT(*) AS grupos, SUM(volvio) AS vuelven,
       SUM(reservas) AS reservas,SUM(margen) AS margen
FROM grupos GROUP BY oferta ORDER BY oferta;
