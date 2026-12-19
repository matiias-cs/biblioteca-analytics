SELECT c.id_compra,c.importe,u.id_impacto,COALESCE(u.canal,'SinAtribuir') AS canal
FROM lab_compras AS c
LEFT JOIN LATERAL (
    SELECT i.id_impacto,i.canal
    FROM lab_impactos AS i
    WHERE i.persona = c.persona
      AND i.hora_impacto BETWEEN c.hora_compra-72 AND c.hora_compra
    ORDER BY i.hora_impacto DESC,i.id_impacto DESC
    LIMIT 1
) AS u ON TRUE
WHERE c.estado='Valida'
ORDER BY c.id_compra;
