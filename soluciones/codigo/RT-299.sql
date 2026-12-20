-- La trampa de los modelos
-- Grupo 13. Consulta de lectura para SQL Server o PostgreSQL.
WITH base AS (
    SELECT u.id_unidad, u.semana, u.riesgo, u.modelo, t.ciudad,
           i.falla, i.duracion_min, t.prueba_sol,
           CASE WHEN u.riesgo = 'Alto' THEN 2 ELSE 10 END AS factor
    FROM lab_unidades AS u
    JOIN lab_talleres AS t ON u.id_taller = t.id_taller
    LEFT JOIN lab_inspecciones AS i ON u.id_unidad = i.id_unidad
), resumen AS (
    SELECT modelo, COUNT(*) AS poblacion,
           SUM(CASE WHEN falla IS NOT NULL THEN factor ELSE 0 END) AS expandida,
           SUM(falla) AS defectos, SUM(falla * factor) AS estimadas
    FROM base
    GROUP BY modelo
)
-- Para las tasas agrega 100.0 * estimadas / NULLIF(poblacion, 0)
-- y 100.0 * estimadas / NULLIF(expandida, 0) al SELECT final.
SELECT modelo, poblacion, expandida, defectos, estimadas
FROM resumen
ORDER BY modelo;
