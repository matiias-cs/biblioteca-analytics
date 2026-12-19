WITH pares AS (
    SELECT c.id_compra,c.importe,i.id_impacto,COALESCE(i.canal,'SinAtribuir') AS canal,
           ROW_NUMBER() OVER (PARTITION BY c.id_compra
                   ORDER BY i.hora_impacto DESC,i.id_impacto DESC) AS pos
    FROM lab_compras AS c
    LEFT JOIN lab_impactos AS i
      ON i.persona=c.persona AND i.hora_impacto BETWEEN c.hora_compra-72 AND c.hora_compra
    WHERE c.estado='Valida'
)
SELECT id_compra,importe,id_impacto,canal FROM pares WHERE pos=1 ORDER BY id_compra;
