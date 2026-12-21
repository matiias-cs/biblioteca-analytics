-- MP-088 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
WITH movimientos AS (
    SELECT m.cuenta,m.mes,c.canal_co,c.alta,m.plazas*30 AS mrr,
           LAG(m.plazas*30,1,0) OVER (PARTITION BY m.cuenta ORDER BY m.mes) AS antes,
           m.plazas*22-m.consultas*6 AS margen
    FROM lab_meses_co m JOIN lab_cuentas_co c ON c.cuenta=m.cuenta
)
SELECT canal_co,SUM(CASE WHEN antes>0 THEN 1 ELSE 0 END) AS previas,
       SUM(CASE WHEN alta=mes THEN 1 ELSE 0 END) AS altas,
       SUM(CASE WHEN antes>0 AND mrr=0 THEN 1 ELSE 0 END) AS bajas,
       SUM(CASE WHEN alta<mes AND antes=0 AND mrr>0 THEN 1 ELSE 0 END) AS reactivadas,
       SUM(CASE WHEN mrr>0 THEN 1 ELSE 0 END) AS finales
FROM movimientos WHERE mes=8 GROUP BY canal_co ORDER BY canal_co;
