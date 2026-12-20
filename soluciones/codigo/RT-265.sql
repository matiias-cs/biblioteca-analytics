-- PostgreSQL y SQL Server. Requiere el grupo 12.
WITH versiones AS (
 SELECT c.lote AS corte,r.*,
 ROW_NUMBER() OVER(PARTITION BY c.lote,r.id_planta,r.dia ORDER BY r.id_evento DESC) AS rn
 FROM lab_catalogo_sol c JOIN lab_registro_sol r ON r.lote<=c.lote AND c.lote IN (4,5)
), fotos AS (
 SELECT v.corte,v.id_planta,v.dia,v.id_evento,p.zona,v.estado,v.kwh,
 (CASE WHEN v.kwh>p.cupo THEN p.cupo ELSE v.kwh END)*p.tarifa_cent AS importe
 FROM versiones v JOIN lab_plantas p ON p.id_planta=v.id_planta WHERE rn=1
), cambios AS (
 SELECT b.zona,(b.dia-1)/7+1 AS semana,
 CASE WHEN a.id_evento<>b.id_evento THEN 1 ELSE 0 END AS tocadas,b.importe-a.importe AS delta
 FROM fotos a JOIN fotos b ON a.id_planta=b.id_planta AND a.dia=b.dia
 WHERE a.corte=4 AND b.corte=5
)
SELECT zona,SUM(CASE WHEN delta>0 THEN delta ELSE 0 END) AS mas,
 SUM(CASE WHEN delta<0 THEN -delta ELSE 0 END) AS menos,
 SUM(delta) AS delta,SUM(ABS(delta)) AS absdelta
FROM cambios GROUP BY zona ORDER BY zona;
