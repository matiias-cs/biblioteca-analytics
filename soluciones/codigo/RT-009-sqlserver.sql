-- Usa una ventana nueva en la base de practica. Activa el plan de ejecucion real.
SET STATISTICS IO ON;
SET STATISTICS TIME ON;
WITH digito AS (
    SELECT n FROM (VALUES(0),(1),(2),(3),(4),(5),(6),(7),(8),(9)) d(n)
)
SELECT e.*, a.n*10+b.n+1 AS copia INTO #lote
FROM lab_envios e CROSS JOIN digito a CROSS JOIN digito b;
CREATE INDEX ix_lote_fecha ON #lote(fecha) INCLUDE (zona,estado,real_min,promesa_min);
SELECT zona, COUNT(*) AS tardios FROM #lote
WHERE CONVERT(char(8),fecha,112)='20260315' AND estado='Entregado' AND real_min>promesa_min
GROUP BY zona ORDER BY zona;
SELECT zona, COUNT(*) AS tardios FROM #lote
WHERE fecha>='20260315' AND fecha<'20260316' AND estado='Entregado' AND real_min>promesa_min
GROUP BY zona ORDER BY zona;
-- Repite las dos consultas aqui si quieres medir la mediana.
DROP TABLE #lote;
SET STATISTICS IO OFF;
SET STATISTICS TIME OFF;
