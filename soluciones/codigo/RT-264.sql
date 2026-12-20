-- PostgreSQL y SQL Server. Requiere el grupo 12.
WITH versiones AS (
 SELECT c.lote AS corte,r.*,
 ROW_NUMBER() OVER(PARTITION BY c.lote,r.id_planta,r.dia ORDER BY r.id_evento DESC) AS rn
 FROM lab_catalogo_sol c JOIN lab_registro_sol r ON r.lote<=c.lote
), fotos AS (
 SELECT v.corte,v.id_planta,v.dia,v.id_evento,p.zona,v.estado,v.kwh,
 (CASE WHEN v.kwh>p.cupo THEN p.cupo ELSE v.kwh END)*p.tarifa_cent AS importe
 FROM versiones v JOIN lab_plantas p ON p.id_planta=v.id_planta WHERE rn=1
)
SELECT corte,COUNT(*) AS claves,SUM(CASE WHEN estado='Valida' THEN 1 ELSE 0 END) AS vigentes,
 SUM(kwh) AS kwh,SUM(importe) AS importe
FROM fotos GROUP BY corte ORDER BY corte;
