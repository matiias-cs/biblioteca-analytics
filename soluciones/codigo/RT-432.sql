-- RT-432 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
WITH movimientos AS (
    SELECT m.cuenta,m.mes,c.canal_co,c.alta,m.plazas*30 AS mrr,
           LAG(m.plazas*30,1,0) OVER (PARTITION BY m.cuenta ORDER BY m.mes) AS antes,
           m.plazas*22-m.consultas*6 AS margen
    FROM lab_meses_co m JOIN lab_cuentas_co c ON c.cuenta=m.cuenta
)
SELECT mes,SUM(antes) AS antes,
       SUM(CASE WHEN mes=alta THEN mrr ELSE 0 END) AS nueva,
       SUM(CASE WHEN mes>alta AND antes=0 THEN mrr ELSE 0 END) AS retorno,
       SUM(CASE WHEN antes>0 AND mrr>antes THEN mrr-antes ELSE 0 END) AS sube,
       SUM(CASE WHEN mrr>0 AND antes>mrr THEN antes-mrr ELSE 0 END) AS reduce,
       SUM(CASE WHEN mrr=0 THEN antes ELSE 0 END) AS baja,SUM(mrr) AS mrr
FROM movimientos GROUP BY mes ORDER BY mes;
