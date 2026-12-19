WITH por_orden AS (
    SELECT o.id_orden, o.proveedor, o.almacen, o.unidades,
           SUM(CASE WHEN r.fecha_recibida<=o.fecha_promesa
                    THEN r.recibidas-r.rechazadas ELSE 0 END) AS aceptadas
    FROM lab_ordenes AS o
    LEFT JOIN lab_recepciones AS r ON r.id_orden=o.id_orden
    WHERE o.estado='Vigente' AND o.fecha_promesa<='2026-09-30'
    GROUP BY o.id_orden,o.proveedor,o.almacen,o.unidades
)
SELECT proveedor, almacen, COUNT(*) AS ordenes,
       SUM(CASE WHEN aceptadas>=unidades THEN 1 ELSE 0 END) AS cumplen,
       SUM(unidades) AS unidades,
       SUM(CASE WHEN aceptadas<unidades THEN unidades-aceptadas ELSE 0 END) AS faltan
FROM por_orden GROUP BY proveedor,almacen ORDER BY proveedor,almacen;
