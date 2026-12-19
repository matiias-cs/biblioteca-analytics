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
),
puestos AS (
    SELECT id_orden, proveedor, pendiente*costo_unit AS valor,
           ROW_NUMBER() OVER (PARTITION BY proveedor ORDER BY pendiente*costo_unit DESC, id_orden) AS puesto
    FROM base WHERE pendiente>0
)
SELECT id_orden, proveedor, valor, puesto FROM puestos WHERE puesto<=3
ORDER BY proveedor,puesto;
