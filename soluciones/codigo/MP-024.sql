WITH base AS (
    SELECT r.*, h.nivel, h.dia_inicio,
           p.fijo_cent + r.kwh*p.kwh_cent AS esperado,
           r.cobrado_cent - (p.fijo_cent + r.kwh*p.kwh_cent) AS dif
    FROM lab_recargas r
    JOIN lab_vigencias h ON h.id_socio=r.id_socio
        AND r.dia>=h.dia_inicio AND r.dia<h.dia_fin
    JOIN lab_planes p ON p.nivel=h.nivel
), periodos AS (
    SELECT 1+(dia-1)/10 AS bloque, dif FROM base
)
SELECT bloque, SUM(CASE WHEN dif<>0 THEN 1 ELSE 0 END) AS errores,
       SUM(CASE WHEN dif>0 THEN dif ELSE 0 END) AS exceso,
       SUM(CASE WHEN dif<0 THEN -dif ELSE 0 END) AS defecto, SUM(dif) AS neto
FROM periodos GROUP BY bloque ORDER BY bloque;
