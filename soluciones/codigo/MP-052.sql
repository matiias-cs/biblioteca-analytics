-- Un panel que explique la muestra
-- Grupo 13. Consulta de lectura para SQL Server o PostgreSQL.
-- Esta consulta de excepciones debe quedar vacía.
SELECT i.id_unidad
FROM lab_inspecciones AS i
LEFT JOIN lab_unidades AS u ON u.id_unidad = i.id_unidad
GROUP BY i.id_unidad
HAVING COUNT(*) > 1 OR COUNT(u.id_unidad) = 0;

-- Detén la actualización si la primera consulta devuelve filas.
-- Para el informe, conserva el detalle de la CTE base antes del resumen.
WITH base AS (
    SELECT u.id_unidad, u.semana, u.riesgo, u.modelo, t.ciudad,
           i.falla, i.duracion_min, t.prueba_sol,
           CASE WHEN u.riesgo = 'Alto' THEN 2 ELSE 10 END AS factor
    FROM lab_unidades AS u
    JOIN lab_talleres AS t ON u.id_taller = t.id_taller
    LEFT JOIN lab_inspecciones AS i ON u.id_unidad = i.id_unidad
)
SELECT semana, COUNT(falla) AS revisadas, SUM(duracion_min) AS minutos,
       SUM(CASE WHEN falla IS NOT NULL THEN prueba_sol ELSE 0 END) AS inspeccion,
       SUM(falla * factor) AS estimadas
FROM base
GROUP BY semana
ORDER BY semana;
