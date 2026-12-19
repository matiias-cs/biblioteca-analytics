-- Esta prueba solo crea objetos temporales dentro de una transaccion.
BEGIN;
CREATE TEMP TABLE lote AS
SELECT e.*, g.n AS copia FROM lab_envios e CROSS JOIN generate_series(1,100) AS g(n);
CREATE INDEX ix_lote_fecha ON lote(fecha) INCLUDE (zona,estado,real_min,promesa_min);
ANALYZE lote;

-- Escribe y ejecuta tus dos consultas en esta misma sesion.
-- Al terminar, ejecuta manualmente la limpieza de las lineas siguientes sin los guiones.
-- ROLLBACK;
