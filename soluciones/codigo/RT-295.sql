-- Una lupa para cada estrato
-- Grupo 13. Consulta de lectura para SQL Server o PostgreSQL.
-- Esta consulta de excepciones debe quedar vacía.
SELECT i.id_unidad
FROM lab_inspecciones AS i
LEFT JOIN lab_unidades AS u ON u.id_unidad = i.id_unidad
GROUP BY i.id_unidad
HAVING COUNT(*) > 1 OR COUNT(u.id_unidad) = 0;

WITH base AS (
    SELECT u.id_unidad, u.semana, u.riesgo, u.modelo, t.ciudad,
           i.falla, i.duracion_min, t.prueba_sol,
           CASE WHEN u.riesgo = 'Alto' THEN 2 ELSE 10 END AS factor
    FROM lab_unidades AS u
    JOIN lab_talleres AS t ON u.id_taller = t.id_taller
    LEFT JOIN lab_inspecciones AS i ON u.id_unidad = i.id_unidad
), grupos AS (
    SELECT semana, ciudad, riesgo, factor, COUNT(*) AS poblacion,
           COUNT(falla) AS revisadas, SUM(falla) AS defectos, SUM(duracion_min) AS minutos
    FROM base
    GROUP BY semana, ciudad, riesgo, factor
)
-- Para depurar, sustituye el SELECT final por SELECT * FROM grupos WHERE revisadas * factor <> poblacion.
SELECT riesgo, SUM(poblacion) AS poblacion, SUM(revisadas) AS revisadas,
       SUM(defectos) AS defectos, SUM(minutos) AS minutos
FROM grupos
WHERE NOT EXISTS (SELECT 1 FROM grupos WHERE revisadas * factor <> poblacion)
GROUP BY riesgo
ORDER BY riesgo;
