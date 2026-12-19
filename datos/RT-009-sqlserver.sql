-- Usa una ventana nueva en la base de practica. Activa el plan de ejecucion real.
SET STATISTICS IO ON;
SET STATISTICS TIME ON;
WITH digito AS (
    SELECT n FROM (VALUES(0),(1),(2),(3),(4),(5),(6),(7),(8),(9)) d(n)
)
SELECT e.*, a.n*10+b.n+1 AS copia INTO #lote
FROM lab_envios e CROSS JOIN digito a CROSS JOIN digito b;
CREATE INDEX ix_lote_fecha ON #lote(fecha) INCLUDE (zona,estado,real_min,promesa_min);

-- Escribe y ejecuta tus dos consultas en esta misma sesion.
-- Al terminar, ejecuta manualmente la limpieza de las lineas siguientes sin los guiones.
-- DROP TABLE #lote;
-- SET STATISTICS IO OFF;
-- SET STATISTICS TIME OFF;
