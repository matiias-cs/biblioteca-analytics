WITH retorno AS (
    SELECT id_grupo, COUNT(*) AS reservas, SUM(margen) AS margen, MIN(dia_relativo) AS primero
    FROM lab_regresos
    WHERE estado='Usada' AND dia_relativo BETWEEN 1 AND 14
    GROUP BY id_grupo
), grupos AS (
    SELECT p.*, COALESCE(r.reservas,0) AS reservas, COALESCE(r.margen,0) AS margen,
           CASE WHEN r.primero IS NULL THEN 0 ELSE 1 END AS volvio, r.primero,
           CASE WHEN p.oferta='Pista' THEN 4 ELSE 0 END AS coste
    FROM lab_partidas p LEFT JOIN retorno r ON p.id_grupo=r.id_grupo
), dias AS (
 SELECT v.dia FROM (VALUES (1),(2),(3),(4),(5),(6),(7),(8),(9),(10),(11),(12),(13),(14)) v(dia)
), diario AS (
 SELECT d.dia, SUM(CASE WHEN oferta='Base' THEN 1 ELSE 0 END) AS base,
        SUM(CASE WHEN oferta='Pista' THEN 1 ELSE 0 END) AS pista
 FROM dias d LEFT JOIN grupos g ON d.dia=g.primero GROUP BY d.dia
)
SELECT dia,base,pista,
 SUM(base) OVER(ORDER BY dia ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS acum_base,
 SUM(pista) OVER(ORDER BY dia ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS acum_pista
FROM diario ORDER BY dia;
