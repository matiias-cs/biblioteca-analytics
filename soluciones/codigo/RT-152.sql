WITH presencia AS (
    SELECT id_cesta,id_libro FROM lab_detalle
    GROUP BY id_cesta,id_libro HAVING SUM(unidades-devueltas)>0
), sin_lluvia AS (
    SELECT p.id_cesta
    FROM presencia p WHERE p.id_libro=4 AND NOT EXISTS (
        SELECT 1 FROM presencia b WHERE b.id_cesta=p.id_cesta AND b.id_libro=5
    )
)
, marcas AS (
    SELECT id_cesta
    FROM presencia
    GROUP BY id_cesta
    HAVING MAX(CASE WHEN id_libro=4 THEN 1 ELSE 0 END)=1
       AND MAX(CASE WHEN id_libro=5 THEN 1 ELSE 0 END)=0
), solo_exclusion AS (
    SELECT id_cesta FROM sin_lluvia EXCEPT SELECT id_cesta FROM marcas
), solo_marcas AS (
    SELECT id_cesta FROM marcas EXCEPT SELECT id_cesta FROM sin_lluvia
)
-- El control de equivalencia debe devolver cero filas.
SELECT id_cesta FROM solo_exclusion
UNION ALL SELECT id_cesta FROM solo_marcas;

WITH presencia AS (
    SELECT id_cesta,id_libro FROM lab_detalle
    GROUP BY id_cesta,id_libro HAVING SUM(unidades-devueltas)>0
), sin_lluvia AS (
    SELECT p.id_cesta
    FROM presencia p WHERE p.id_libro=4 AND NOT EXISTS (
        SELECT 1 FROM presencia b WHERE b.id_cesta=p.id_cesta AND b.id_libro=5
    )
)
SELECT c.canal,COUNT(*) AS elegibles FROM sin_lluvia a
JOIN lab_cestas c ON a.id_cesta=c.id_cesta GROUP BY c.canal ORDER BY c.canal;
