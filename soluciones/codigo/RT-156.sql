WITH base AS (
    SELECT r.*, h.nivel, h.dia_inicio,
           p.fijo_cent + r.kwh*p.kwh_cent AS esperado,
           r.cobrado_cent - (p.fijo_cent + r.kwh*p.kwh_cent) AS dif
    FROM lab_recargas r
    JOIN lab_vigencias h ON h.id_socio=r.id_socio
        AND r.dia>=h.dia_inicio AND r.dia<h.dia_fin
    JOIN lab_planes p ON p.nivel=h.nivel
), orden AS (
    SELECT punto,id_sesion,ABS(dif) AS absoluto,
           ROW_NUMBER() OVER(PARTITION BY punto ORDER BY ABS(dif) DESC,id_sesion) AS fila
    FROM base
)
SELECT punto,id_sesion,absoluto FROM orden WHERE fila=1 ORDER BY punto;

-- Alternativa para comparar en la misma base de practica.
WITH base AS (
    SELECT r.*, h.nivel, h.dia_inicio,
           p.fijo_cent + r.kwh*p.kwh_cent AS esperado,
           r.cobrado_cent - (p.fijo_cent + r.kwh*p.kwh_cent) AS dif
    FROM lab_recargas r
    JOIN lab_vigencias h ON h.id_socio=r.id_socio
        AND r.dia>=h.dia_inicio AND r.dia<h.dia_fin
    JOIN lab_planes p ON p.nivel=h.nivel
), maximos AS (
    SELECT punto, MAX(ABS(dif)) AS absoluto FROM base GROUP BY punto
)
SELECT b.punto,MIN(b.id_sesion) AS id_sesion,m.absoluto
FROM base b JOIN maximos m ON b.punto=m.punto AND ABS(b.dif)=m.absoluto
GROUP BY b.punto,m.absoluto ORDER BY b.punto;
