WITH historial AS (
    SELECT h.*, LAG(nivel) OVER (PARTITION BY id_socio ORDER BY dia_inicio) AS previo
    FROM lab_vigencias h
), cambios AS (
    SELECT CONCAT(h.previo,'-',h.nivel) AS paso,
        r.cobrado_cent-p.fijo_cent-r.kwh*p.kwh_cent AS dif,
        r.cobrado_cent-a.fijo_cent-r.kwh*a.kwh_cent AS dif_ant
    FROM historial h JOIN lab_recargas r
        ON h.id_socio=r.id_socio AND r.dia=h.dia_inicio
    JOIN lab_planes p ON p.nivel=h.nivel
    JOIN lab_planes a ON a.nivel=h.previo
    WHERE h.dia_inicio>1
)
SELECT paso, COUNT(*) AS sesiones, SUM(CASE WHEN dif<>0 THEN 1 ELSE 0 END) AS errores,
       SUM(dif) AS neto,
       SUM(CASE WHEN dif<>0 AND dif_ant=0 THEN 1 ELSE 0 END) AS coincide_anterior
FROM cambios GROUP BY paso ORDER BY paso;
