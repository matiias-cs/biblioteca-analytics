-- PostgreSQL y SQL Server. Requiere el grupo 12.
WITH versiones AS (
 SELECT r.*,ROW_NUMBER() OVER(PARTITION BY id_planta,dia ORDER BY id_evento DESC) AS rn
 FROM lab_registro_sol r
), diario AS (
 SELECT v.id_planta,v.dia,(v.dia-1)/7+1 AS semana,p.zona,v.estado,v.kwh,
        CASE WHEN v.kwh>p.cupo THEN p.cupo ELSE v.kwh END AS pagables,p.tarifa_cent
 FROM versiones v JOIN lab_plantas p ON p.id_planta=v.id_planta WHERE rn=1
)
SELECT zona,COUNT(*) AS claves,
 SUM(CASE WHEN estado='Valida' THEN 1 ELSE 0 END) AS vigentes,
 SUM(CASE WHEN estado='Anulada' THEN 1 ELSE 0 END) AS anuladas,
 SUM(kwh) AS kwh,SUM(pagables*tarifa_cent) AS importe
FROM diario GROUP BY zona ORDER BY zona;
