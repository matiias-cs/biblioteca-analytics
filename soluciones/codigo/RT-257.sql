-- PostgreSQL y SQL Server. Requiere el grupo 12.
WITH claves AS (
 SELECT lote,id_planta,dia
 FROM lab_registro_sol GROUP BY lote,id_planta,dia
), inventario AS (
 SELECT lote,COUNT(*) AS claves,COUNT(DISTINCT ((dia-1)/7)+1) AS semanas
 FROM claves GROUP BY lote
)
SELECT r.lote,COUNT(*) AS filas,i.claves,i.semanas
FROM lab_registro_sol r JOIN inventario i ON i.lote=r.lote
GROUP BY r.lote,i.claves,i.semanas ORDER BY r.lote;
