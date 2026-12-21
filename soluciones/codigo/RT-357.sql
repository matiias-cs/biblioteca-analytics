-- Grupo 16. Consulta de control para SQL Server o PostgreSQL.
WITH historia AS (
    SELECT c.*,
        ROW_NUMBER() OVER (PARTITION BY orden, rev ORDER BY evento) AS copia,
        MAX(rev) OVER (PARTITION BY orden ORDER BY evento ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS maxima,
        ROW_NUMBER() OVER (PARTITION BY orden ORDER BY rev DESC, evento DESC) AS prioridad,
        ROW_NUMBER() OVER (PARTITION BY orden ORDER BY evento DESC) AS llegada
    FROM lab_capturas_rp AS c
)
-- Para inspeccionar las diferencias, sustituye el SELECT final por
-- SELECT * FROM historia WHERE prioridad <> llegada AND (prioridad=1 OR llegada=1)
SELECT lote, COUNT(*) AS filas,
       SUM(CASE WHEN copia > 1 THEN 1 ELSE 0 END) AS repetida,
       SUM(CASE WHEN rev = 2 THEN 1 ELSE 0 END) AS correccion,
       SUM(CASE WHEN rev < maxima THEN 1 ELSE 0 END) AS desfasada
FROM historia
GROUP BY lote
ORDER BY lote;
