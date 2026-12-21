-- RT-448 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
WITH poblacion AS (
    SELECT b.cuenta,b.plazas*30 AS mrr,
           CASE WHEN a.activas=0 AND b.activas=0 THEN 1 ELSE 0 END AS senal
    FROM lab_meses_co a JOIN lab_meses_co b ON a.cuenta=b.cuenta
    WHERE a.mes=6 AND b.mes=7 AND a.plazas>0 AND b.plazas>0
)
SELECT p.senal,COUNT(*) AS cuentas,
       SUM(CASE WHEN f.plazas=0 THEN 1 ELSE 0 END) AS bajas,SUM(p.mrr) AS mrr
FROM poblacion p JOIN lab_meses_co f ON f.cuenta=p.cuenta AND f.mes=8
GROUP BY p.senal ORDER BY p.senal;
