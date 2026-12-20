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
), casos AS (
 SELECT c.id_caso,c.semana,c.motivo,c.canal,
 CASE WHEN c.inicio+30<60480 THEN 1 ELSE 0 END AS madura,
 CASE WHEN c.inicio+30<60480 AND c.primera<=c.inicio+30 THEN 1 ELSE 0 END AS a_tiempo,
 CASE WHEN r.id_caso IS NOT NULL THEN 1 ELSE 0 END AS observables,
 CASE WHEN r.textos>0 THEN 1 ELSE 0 END AS repiten
 FROM casos0 c LEFT JOIN retorno r ON c.id_caso=r.id_caso
)
-- Para alimentar Power BI, sustituye la consulta final por SELECT * FROM casos.
SELECT semana,COUNT(*) AS casos,SUM(madura) AS madura,SUM(a_tiempo) AS a_tiempo,
 SUM(observables) AS observables,SUM(repiten) AS repiten
FROM casos GROUP BY semana ORDER BY semana;
