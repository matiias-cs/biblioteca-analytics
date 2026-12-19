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
), por_ruta AS (
    SELECT r.hijo AS id_item,SUM(r.factor*e.unidades) AS unidades, COUNT(*) AS filas
    FROM rutas r JOIN lab_articulos p ON p.id_item=r.hijo AND p.clase='Pieza'
    JOIN lab_encargos e ON r.id_kit=e.id_kit AND e.estado='Firme'
    GROUP BY r.hijo
), demanda AS (
    SELECT id_kit,SUM(unidades) AS kits FROM lab_encargos
    WHERE estado='Firme' GROUP BY id_kit
), comprimida AS (
    SELECT r.id_item,SUM(r.unidades*d.kits) AS unidades,COUNT(*) AS filas
    FROM receta r JOIN demanda d ON r.id_kit=d.id_kit GROUP BY r.id_item
)
SELECT COALESCE(a.id_item,b.id_item) AS id_item,a.filas AS antes,b.filas AS despues,
       a.unidades AS necesario,b.unidades-a.unidades AS diferencia
FROM por_ruta a FULL OUTER JOIN comprimida b ON a.id_item=b.id_item
ORDER BY COALESCE(a.id_item,b.id_item)
OPTION (MAXRECURSION 50);
