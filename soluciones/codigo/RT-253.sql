WITH detalle AS (
 SELECT c.*,i.plazo,i.penalidad,a.acepta,a.despacho,a.acepta+i.plazo AS limite,
   CASE WHEN a.id_cot IS NOT NULL THEN 1 ELSE 0 END AS aceptada,
   CASE WHEN c.grupo='Vale' THEN 12 ELSE 0 END AS vale
 FROM lab_cotiza c JOIN lab_impresos i ON c.linea=i.linea
 LEFT JOIN lab_confirmadas a ON a.id_cot=c.id_cot
), resultados AS (
 SELECT *,aceptada*(lista-costo-vale) AS margen,
 CASE WHEN limite<=42 AND (despacho=0 OR despacho>limite) THEN 1 ELSE 0 END AS tarde
 FROM detalle
)
SELECT CONCAT(linea,'-',grupo) AS clave,COUNT(*) AS cotizaciones,SUM(aceptada) AS aceptadas,SUM(margen) AS margen
FROM resultados WHERE dia<=37 GROUP BY linea,grupo ORDER BY linea,grupo;
