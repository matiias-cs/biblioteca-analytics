-- PostgreSQL y SQL Server. Requiere el grupo 12.
WITH inicial AS (
 SELECT id_caso,MIN(minuto) AS primera
 FROM lab_contactos WHERE actor='Agente' GROUP BY id_caso
), casos0 AS (
 SELECT q.id_caso,q.inicio,q.motivo,q.canal,q.inicio/10080+1 AS semana,i.primera
 FROM lab_consultas q LEFT JOIN inicial i ON i.id_caso=q.id_caso
)
SELECT canal,COUNT(*) AS madura,
 SUM(CASE WHEN primera<=inicio+30 THEN 1 ELSE 0 END) AS a_tiempo,
 SUM(CASE WHEN primera>inicio+30 THEN 1 ELSE 0 END) AS tarde,
 SUM(CASE WHEN primera IS NULL THEN 1 ELSE 0 END) AS sin_agente
FROM casos0 WHERE inicio+30<60480 GROUP BY canal ORDER BY canal;
