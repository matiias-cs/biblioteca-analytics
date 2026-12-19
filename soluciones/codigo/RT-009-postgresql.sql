-- Esta prueba solo crea objetos temporales dentro de una transaccion.
BEGIN;
CREATE TEMP TABLE lote AS
SELECT e.*, g.n AS copia FROM lab_envios e CROSS JOIN generate_series(1,100) AS g(n);
CREATE INDEX ix_lote_fecha ON lote(fecha) INCLUDE (zona,estado,real_min,promesa_min);
ANALYZE lote;
EXPLAIN (ANALYZE, BUFFERS)
SELECT zona, COUNT(*) AS tardios FROM lote
WHERE to_char(fecha,'YYYYMMDD')='20260315' AND estado='Entregado' AND real_min>promesa_min
GROUP BY zona ORDER BY zona;
EXPLAIN (ANALYZE, BUFFERS)
SELECT zona, COUNT(*) AS tardios FROM lote
WHERE fecha>='2026-03-15' AND fecha<'2026-03-16' AND estado='Entregado' AND real_min>promesa_min
GROUP BY zona ORDER BY zona;
-- Quita EXPLAIN en ambas consultas para contrastar tambien los resultados.
SELECT zona, COUNT(*) AS tardios FROM lote
WHERE fecha>='2026-03-15' AND fecha<'2026-03-16' AND estado='Entregado' AND real_min>promesa_min
GROUP BY zona ORDER BY zona;
ROLLBACK;
