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
), diario AS (
    SELECT e.dia,r.id_item,SUM(e.unidades*r.unidades) AS uso
    FROM lab_encargos e JOIN receta r ON e.id_kit=r.id_kit
    WHERE e.estado='Firme' GROUP BY e.dia,r.id_item
), saldos AS (
    SELECT a.id_item,d.dia,a.stock-
        SUM(COALESCE(u.uso,0)) OVER (PARTITION BY a.id_item ORDER BY d.dia
                                   ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS saldo
    FROM lab_articulos a CROSS JOIN (SELECT DISTINCT dia FROM lab_encargos) d
    LEFT JOIN diario u ON u.id_item=a.id_item AND u.dia=d.dia
    WHERE a.clase='Pieza'
)
SELECT id_item,COALESCE(MIN(CASE WHEN saldo<0 THEN dia END),0) AS primer_dia,
       MAX(CASE WHEN dia=12 THEN saldo END) AS saldo_final
FROM saldos GROUP BY id_item ORDER BY id_item
OPTION (MAXRECURSION 50);
