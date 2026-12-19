SELECT 1+(dia_regreso-1)/7 AS semana,COUNT(*) AS filas,COUNT(DISTINCT id_giro) AS giros,
 SUM(aptas+rotas) AS unidades
FROM lab_retornos GROUP BY 1+(dia_regreso-1)/7 ORDER BY semana;
