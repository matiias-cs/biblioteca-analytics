WITH flujos AS (
 SELECT dia_salida AS dia,enviadas,0 AS regresan FROM lab_giros
 UNION ALL SELECT dia_regreso,0,aptas+rotas FROM lab_retornos
), diario AS (
 SELECT dia,SUM(enviadas) AS enviadas,SUM(regresan) AS regresan FROM flujos GROUP BY dia
), cierre AS (
 SELECT diario.*,SUM(enviadas-regresan) OVER(ORDER BY dia ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS saldo
 FROM diario
)
SELECT dia,enviadas,regresan,saldo FROM cierre WHERE regresan>enviadas ORDER BY dia;
