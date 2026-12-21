WITH cola AS (
    SELECT clip_id, idioma, defecto, puntaje,
           ROW_NUMBER() OVER(ORDER BY puntaje DESC,clip_id) AS posicion,
           RANK() OVER(ORDER BY puntaje DESC) AS puesto
    FROM lab_clips_li WHERE dia BETWEEN 11 AND 20
)
-- Para repetir el conteo incluyendo empates cambia posicion por puesto.
SELECT idioma, COUNT(*) AS revisados, SUM(defecto) AS vp, SUM(1-defecto) AS fp
FROM cola WHERE posicion<=280 GROUP BY idioma ORDER BY idioma;
