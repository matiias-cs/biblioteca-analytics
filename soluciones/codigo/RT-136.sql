-- Este control debe devolver cero filas.
SELECT r.id_sesion, COUNT(h.id_socio) AS versiones
FROM lab_recargas r LEFT JOIN lab_vigencias h ON r.id_socio=h.id_socio
    AND r.dia>=h.dia_inicio AND r.dia<h.dia_fin
GROUP BY r.id_sesion HAVING COUNT(h.id_socio)<>1;

WITH base AS (
    SELECT r.*, h.nivel, h.dia_inicio,
           p.fijo_cent + r.kwh*p.kwh_cent AS esperado,
           r.cobrado_cent - (p.fijo_cent + r.kwh*p.kwh_cent) AS dif
    FROM lab_recargas r
    JOIN lab_vigencias h ON h.id_socio=r.id_socio
        AND r.dia>=h.dia_inicio AND r.dia<h.dia_fin
    JOIN lab_planes p ON p.nivel=h.nivel
)
SELECT punto, COUNT(*) AS sesiones, SUM(esperado) AS esperado, SUM(cobrado_cent) AS cobrado,
       SUM(CASE WHEN dif<>0 THEN 1 ELSE 0 END) AS errores
FROM base GROUP BY punto ORDER BY punto;
