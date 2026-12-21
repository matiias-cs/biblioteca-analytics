-- MP-086 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
WITH movimientos AS (
    SELECT m.cuenta,m.mes,c.canal_co,c.alta,m.plazas*30 AS mrr,
           LAG(m.plazas*30,1,0) OVER (PARTITION BY m.cuenta ORDER BY m.mes) AS antes,
           m.plazas*22-m.consultas*6 AS margen
    FROM lab_meses_co m JOIN lab_cuentas_co c ON c.cuenta=m.cuenta
)
-- Para importar el detalle conserva cuenta, mes, canal y movimientos.
SELECT mes,SUM(antes) AS antes,SUM(CASE WHEN mrr<antes THEN antes-mrr ELSE 0 END) AS perdidas,
       SUM(CASE WHEN mrr>antes THEN mrr-antes ELSE 0 END) AS crece,
       SUM(mrr) AS mrr,SUM(margen) AS margen
FROM movimientos WHERE mes>=2 GROUP BY mes ORDER BY mes;
