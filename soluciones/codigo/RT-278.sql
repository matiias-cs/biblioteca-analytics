-- PostgreSQL y SQL Server. Requiere el grupo 12.
WITH inicial AS (
 SELECT id_caso,MIN(minuto) AS primera
 FROM lab_contactos WHERE actor='Agente' GROUP BY id_caso
), casos0 AS (
 SELECT q.id_caso,q.inicio,q.motivo,q.canal,q.inicio/10080+1 AS semana,i.primera
 FROM lab_consultas q LEFT JOIN inicial i ON i.id_caso=q.id_caso
), cortes AS (
 SELECT d.dia,d.dia*1440 AS limite FROM (VALUES(7),(14),(21),(28),(35),(42)) AS d(dia)
)
SELECT d.dia,
 SUM(CASE WHEN c.primera IS NULL OR c.primera>=d.limite THEN 1 ELSE 0 END) AS cola,
 SUM(CASE WHEN c.inicio+30<d.limite AND (c.primera IS NULL OR c.primera>=d.limite) THEN 1 ELSE 0 END) AS vencidos,
 SUM(CASE WHEN c.primera>=d.limite-1440 AND c.primera<d.limite THEN 1 ELSE 0 END) AS respondidos
FROM cortes d JOIN casos0 c ON c.inicio<d.limite GROUP BY d.dia ORDER BY d.dia;
