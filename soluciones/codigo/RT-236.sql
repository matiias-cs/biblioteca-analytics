WITH etapa AS (
 SELECT c.corrida,1+(r.dia_regreso-1)/7 AS semana,r.id_retorno,r.aptas+r.rotas AS unidades
 FROM lab_retornos r CROSS JOIN (VALUES ('X'),('Y')) c(corrida)
)
SELECT semana,COUNT(*) AS etapa,SUM(CASE WHEN corrida='Y' THEN 1 ELSE 0 END) AS visible,
 SUM(CASE WHEN corrida='Y' THEN unidades ELSE 0 END) AS unidades
FROM etapa GROUP BY semana ORDER BY semana;
