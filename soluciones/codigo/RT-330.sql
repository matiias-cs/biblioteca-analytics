-- Misma etiqueta, dos variedades
-- Grupo 15. Consulta de lectura para SQL Server o PostgreSQL.
WITH etiquetas AS (
    SELECT id_envio, codigo, COUNT(*) AS n, COUNT(DISTINCT variedad) AS variedades
    FROM lab_bandejas_ra
    GROUP BY id_envio, codigo
)
SELECT e.lote,
       SUM(CASE WHEN t.n > 1 THEN 1 ELSE 0 END) AS repetidos,
       SUM(CASE WHEN t.variedades > 1 THEN 1 ELSE 0 END) AS conflictos,
       SUM(t.n - 1) AS exceso
FROM etiquetas AS t
JOIN lab_envios_ra AS e ON e.id_envio = t.id_envio
GROUP BY e.lote
ORDER BY e.lote;
