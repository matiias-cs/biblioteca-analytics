WITH recibo AS (
    SELECT id_orden, SUM(recibidas - rechazadas) AS aceptadas
    FROM lab_recepciones
    WHERE fecha_recibida <= '2026-09-30'
    GROUP BY id_orden
), base AS (
    SELECT o.id_orden, o.proveedor, o.almacen, o.fecha_promesa, o.costo_unit,
           COALESCE(r.aceptadas, 0) AS aceptadas,
           CASE WHEN o.unidades > COALESCE(r.aceptadas, 0)
                THEN o.unidades - COALESCE(r.aceptadas, 0) ELSE 0 END AS pendiente
    FROM lab_ordenes AS o
    LEFT JOIN recibo AS r ON r.id_orden = o.id_orden
    WHERE o.estado = 'Vigente' AND o.fecha_promesa <= '2026-09-30'
)
SELECT almacen, COUNT(*) AS ordenes,
       SUM(CASE WHEN aceptadas=0 THEN 1 ELSE 0 END) AS sin_unidades,
       SUM(CASE WHEN aceptadas>0 AND pendiente>0 THEN 1 ELSE 0 END) AS parciales,
       SUM(pendiente) AS saldo, SUM(pendiente*costo_unit) AS valor
FROM base
GROUP BY almacen ORDER BY almacen;
