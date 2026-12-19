WITH ventana AS (
 SELECT p.flor,p.dia,SUM(d.vendidos) AS vendidos,SUM(d.solicitados) AS solicitados
 FROM lab_pedidos_flor p JOIN lab_pedidos_flor d ON p.flor=d.flor AND d.dia BETWEEN p.dia-6 AND p.dia
 GROUP BY p.flor,p.dia HAVING COUNT(DISTINCT d.dia)=7 AND COUNT(*)=7
)
SELECT flor,vendidos,solicitados FROM ventana WHERE dia=28 ORDER BY flor;
