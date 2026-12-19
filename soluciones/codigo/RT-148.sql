WITH base AS (
    SELECT r.*, h.nivel, h.dia_inicio,
           p.fijo_cent + r.kwh*p.kwh_cent AS esperado,
           r.cobrado_cent - (p.fijo_cent + r.kwh*p.kwh_cent) AS dif
    FROM lab_recargas r
    JOIN lab_vigencias h ON h.id_socio=r.id_socio
        AND r.dia>=h.dia_inicio AND r.dia<h.dia_fin
    JOIN lab_planes p ON p.nivel=h.nivel
), contraste AS (
    SELECT b.*, b.cobrado_cent-p.fijo_cent-b.kwh*p.kwh_cent AS dif_nueva
    FROM base b JOIN lab_vigencias h ON h.id_socio=b.id_socio
        AND h.dia_inicio<=60 AND h.dia_fin>60
    JOIN lab_planes p ON h.nivel=p.nivel
)
SELECT punto,
    SUM(CASE WHEN dif_nueva<>dif THEN 1 ELSE 0 END) AS cambia,
    SUM(CASE WHEN dif=0 AND dif_nueva<>0 THEN 1 ELSE 0 END) AS falsa,
    SUM(CASE WHEN dif<>0 AND dif_nueva=0 THEN 1 ELSE 0 END) AS omitida
FROM contraste GROUP BY punto ORDER BY punto;
