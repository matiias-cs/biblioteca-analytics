-- SQL Server o Azure SQL Database, en una base de práctica.
-- Ejecuta primero la consulta sin índice adicional.
SELECT minuto,id_mov,tipo,soles FROM dbo.lab_movimientos
WHERE id_pulsera=170 AND minuto>=0 AND minuto<120 ORDER BY minuto,id_mov;
-- Prueba opcional en una copia y con permiso de creación. Ejecuta el bloque una sola vez.
-- CREATE INDEX ix_mov_pulsera_minuto ON dbo.lab_movimientos (id_pulsera,minuto,id_mov)
-- INCLUDE (tipo,soles);
-- Repite la misma consulta y mide. Usa otra pulsera para comprobar la selectividad.
