-- Alternativa para comparar en el mismo motor:
-- WHERE 1 + (r.dia_regreso - 1) / 7 = 3
SELECT g.id_destino,SUM(r.aptas) AS aptas,SUM(r.rotas) AS rotas,SUM(r.aptas*d.garantia) AS liberado
FROM lab_retornos r JOIN lab_giros g ON g.id_giro=r.id_giro JOIN lab_destinos d ON d.id_destino=g.id_destino
WHERE r.dia_regreso>=15 AND r.dia_regreso<22
GROUP BY g.id_destino ORDER BY g.id_destino;
