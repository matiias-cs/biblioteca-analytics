WITH rutas AS (
    SELECT a.id_item AS id_kit, m.hijo, m.cantidad AS factor
    FROM lab_articulos a JOIN lab_montaje m ON a.id_item=m.padre
    WHERE a.clase='Kit'
    UNION ALL
    SELECT r.id_kit, m.hijo, r.factor*m.cantidad
    FROM rutas r JOIN lab_montaje m ON r.hijo=m.padre
), receta AS (
    SELECT r.id_kit, r.hijo AS id_item, SUM(r.factor) AS unidades
    FROM rutas r JOIN lab_articulos p ON p.id_item=r.hijo
    WHERE p.clase='Pieza'
    GROUP BY r.id_kit,r.hijo
)
SELECT a.id_item,
       SUM(CASE WHEN r.id_kit=21 THEN r.unidades ELSE 0 END) AS rana,
       SUM(CASE WHEN r.id_kit=22 THEN r.unidades ELSE 0 END) AS lince,
       SUM(CASE WHEN r.id_kit=23 THEN r.unidades ELSE 0 END) AS buho
FROM lab_articulos a LEFT JOIN receta r ON a.id_item=r.id_item
WHERE a.clase='Pieza' GROUP BY a.id_item ORDER BY a.id_item
OPTION (MAXRECURSION 50);
