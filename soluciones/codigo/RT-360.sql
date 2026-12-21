-- Grupo 16. Consulta de control para SQL Server o PostgreSQL.
WITH enlaces AS (
    SELECT o.orden, o.id_tarifa AS registrada, o.minutos, p.id_tarifa, p.tarifa_cent, p.meta_min,
           COUNT(p.id_tarifa) OVER (PARTITION BY o.orden) AS coincidencias
    FROM lab_partes_rp AS o
    LEFT JOIN lab_precios_rp AS p ON p.id_servicio = o.id_servicio
         AND o.dia_serv BETWEEN p.desde_dia AND p.hasta_dia
)
-- Para diagnosticar en detalle, selecciona las filas con coincidencias <> 1.
-- Si falla una validación, se bloquea el resumen completo.
SELECT id_tarifa, COUNT(*) AS filas, SUM(tarifa_cent) AS bruto_cent,
       SUM(CASE WHEN minutos > meta_min THEN 1 ELSE 0 END) AS tarde
FROM enlaces
WHERE NOT EXISTS (
    SELECT 1 FROM enlaces AS e WHERE e.coincidencias <> 1 OR e.registrada <> e.id_tarifa
)
GROUP BY id_tarifa
ORDER BY id_tarifa;
