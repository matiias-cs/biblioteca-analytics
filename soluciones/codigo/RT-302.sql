-- Un cero que merece otra mirada
-- Grupo 13. Consulta de lectura para SQL Server o PostgreSQL.
WITH base AS (
    SELECT u.id_unidad, u.semana, u.riesgo, u.modelo, t.ciudad,
           i.falla, i.duracion_min, t.prueba_sol,
           CASE WHEN u.riesgo = 'Alto' THEN 2 ELSE 10 END AS factor
    FROM lab_unidades AS u
    JOIN lab_talleres AS t ON u.id_taller = t.id_taller
    LEFT JOIN lab_inspecciones AS i ON u.id_unidad = i.id_unidad
), grupos AS (
    SELECT semana, ciudad, riesgo, COUNT(*) AS poblacion,
           CASE WHEN COUNT(falla) > 0 AND SUM(falla) = 0 THEN 1 ELSE 0 END AS cero
    FROM base
    GROUP BY semana, ciudad, riesgo
)
SELECT ciudad, COUNT(*) AS grupos, SUM(cero) AS sin_fallas,
       SUM(cero * poblacion) AS expuestas
FROM grupos
GROUP BY ciudad
ORDER BY ciudad;
