WITH s AS (
 SELECT COUNT(*) AS filas,SUM(aptas) AS buenas,SUM(rotas) AS malas
 FROM lab_retornos WHERE dia_regreso BETWEEN 15 AND 21
)
SELECT 'Original' AS mapa,filas,buenas AS aptas,malas AS rotas,buenas+malas AS unidades FROM s
UNION ALL
SELECT 'Invertida',filas,malas,buenas,buenas+malas FROM s;
