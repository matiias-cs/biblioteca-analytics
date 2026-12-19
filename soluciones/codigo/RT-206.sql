WITH usadas AS (
 SELECT id_grupo FROM lab_regresos WHERE estado='Usada' AND dia_relativo BETWEEN 1 AND 14
), partes AS (
 SELECT p.sala,p.id_grupo,1 AS volvio FROM lab_partidas p
 WHERE EXISTS (SELECT 1 FROM usadas u WHERE u.id_grupo=p.id_grupo)
 UNION ALL
 SELECT p.sala,p.id_grupo,0 AS volvio FROM lab_partidas p
 WHERE NOT EXISTS (SELECT 1 FROM usadas u WHERE u.id_grupo=p.id_grupo)
)
SELECT sala,COUNT(*) AS grupos,SUM(volvio) AS vuelven,SUM(1-volvio) AS sin_regreso
FROM partes GROUP BY sala ORDER BY sala;
