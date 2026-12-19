-- Si hay versiones distintas, detener la publicación.
WITH versiones AS (
 SELECT DISTINCT secuencia,op,id_ticket,dia_servicio,id_local,importe,costo,canal
 FROM lab_cambios
)
SELECT secuencia FROM versiones GROUP BY secuencia HAVING COUNT(*)>1;

WITH versiones AS (
 SELECT DISTINCT secuencia,op,id_ticket,dia_servicio,id_local,importe,costo,canal
 FROM lab_cambios
), recepcion AS (
 SELECT lote,op,ROW_NUMBER() OVER(PARTITION BY secuencia ORDER BY lote,id_fila) AS pos
 FROM lab_cambios
)
SELECT lote, COUNT(*) AS filas,
 SUM(CASE WHEN pos=1 THEN 1 ELSE 0 END) AS eventos,
 SUM(CASE WHEN pos>1 THEN 1 ELSE 0 END) AS copias,
 SUM(CASE WHEN pos=1 AND op='D' THEN 1 ELSE 0 END) AS bajas
FROM recepcion
WHERE NOT EXISTS (SELECT secuencia FROM versiones GROUP BY secuencia HAVING COUNT(*)>1)
GROUP BY lote ORDER BY lote;
