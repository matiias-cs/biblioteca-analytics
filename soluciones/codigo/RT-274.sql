-- PostgreSQL y SQL Server. Requiere el grupo 12.
WITH inicial AS (
 SELECT id_caso,MIN(minuto) AS primera
 FROM lab_contactos WHERE actor='Agente' GROUP BY id_caso
), casos0 AS (
 SELECT q.id_caso,q.inicio,q.motivo,q.canal,q.inicio/10080+1 AS semana,i.primera
 FROM lab_consultas q LEFT JOIN inicial i ON i.id_caso=q.id_caso
), retorno AS (
 SELECT c.id_caso,COUNT(m.id_contacto) AS textos,
 MAX(CASE WHEN m.minuto<c.primera+1440 THEN 1 ELSE 0 END) AS antes24
 FROM casos0 c LEFT JOIN lab_contactos m ON m.id_caso=c.id_caso
 AND m.actor='Cliente' AND m.minuto>c.primera AND m.minuto<=c.primera+1440
 WHERE c.primera+1440<60480 GROUP BY c.id_caso
)
SELECT c.canal,COUNT(*) AS observables,SUM(CASE WHEN r.textos>0 THEN 1 ELSE 0 END) AS repiten,
 SUM(r.antes24) AS antes24,SUM(r.textos) AS textos
FROM casos0 c JOIN retorno r ON r.id_caso=c.id_caso GROUP BY c.canal ORDER BY c.canal;
