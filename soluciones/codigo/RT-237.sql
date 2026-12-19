WITH muestra AS (
 SELECT * FROM lab_retornos WHERE id_retorno IN (189,222)
), versiones AS (
 SELECT 'Original' AS version,id_giro,aptas,rotas FROM muestra
 UNION ALL SELECT 'Alterada',CASE id_retorno WHEN 189 THEN 165 ELSE 142 END,aptas,rotas FROM muestra
)
SELECT v.version,SUM(v.aptas) AS aptas,SUM(v.rotas) AS rotas,SUM(v.aptas*d.garantia) AS liberado
FROM versiones v JOIN lab_giros g ON v.id_giro=g.id_giro
JOIN lab_destinos d ON g.id_destino=d.id_destino GROUP BY v.version;
