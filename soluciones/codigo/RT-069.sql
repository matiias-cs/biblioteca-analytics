WITH candidatos AS (
    SELECT c.id_compra,c.importe,i.canal,
           ROW_NUMBER() OVER (PARTITION BY c.id_compra
             ORDER BY i.hora_impacto DESC,i.id_impacto DESC) AS pos
    FROM lab_compras AS c
    LEFT JOIN lab_impactos AS i
      ON i.persona=c.persona AND i.hora_impacto BETWEEN c.hora_compra-72 AND c.hora_compra
    WHERE c.estado='Valida'
), credito AS (
    SELECT COALESCE(canal,'SinAtribuir') AS canal,COUNT(*) AS compras,SUM(importe) AS ventas
    FROM candidatos WHERE pos=1
    GROUP BY COALESCE(canal,'SinAtribuir')
), lista AS (
    SELECT canal FROM lab_medios UNION ALL SELECT 'SinAtribuir'
)
SELECT l.canal,COALESCE(c.compras,0) AS compras,COALESCE(c.ventas,0) AS ventas
FROM lista AS l LEFT JOIN credito AS c ON c.canal=l.canal
ORDER BY l.canal;
