-- RT-443 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
WITH pausas AS (
    SELECT cuenta,mes,mes-ROW_NUMBER() OVER(PARTITION BY cuenta ORDER BY mes) AS isla
    FROM lab_meses_co WHERE plazas=0
), series AS (
    SELECT cuenta,isla,MAX(mes) AS fin,COUNT(*) AS longitud
    FROM pausas GROUP BY cuenta,isla
)
SELECT c.canal_co,COUNT(*) AS rachas,SUM(CASE WHEN s.fin<8 THEN 1 ELSE 0 END) AS cerradas,
       MAX(s.longitud) AS mayor
FROM series s JOIN lab_cuentas_co c ON c.cuenta=s.cuenta
GROUP BY c.canal_co ORDER BY c.canal_co;
