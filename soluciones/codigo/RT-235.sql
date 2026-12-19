SELECT b.corrida,SUM(c.filas) AS filas,SUM(b.leidas) AS leidas,SUM(b.copiadas) AS copiadas,
 SUM(c.filas-b.copiadas) AS brecha,
 SUM(CASE WHEN b.estado='Correcta' AND b.leidas=c.filas AND b.copiadas=c.filas THEN 0 ELSE 1 END) AS mala
FROM lab_copias b JOIN lab_control_lago c ON c.semana=b.semana
GROUP BY b.corrida ORDER BY b.corrida;
