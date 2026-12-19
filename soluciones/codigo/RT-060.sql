-- Ejecuta antes y despues de crear un indice en tu copia de trabajo.
SELECT COUNT(*) AS ordenes, SUM(unidades*costo_unit) AS monto
FROM lab_ordenes
WHERE almacen='Puerto' AND estado='Vigente'
  AND fecha_promesa >= '2026-09-15' AND fecha_promesa < '2026-09-22';
