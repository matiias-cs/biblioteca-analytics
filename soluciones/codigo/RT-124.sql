WITH orden AS (
    SELECT p.*, ROW_NUMBER() OVER (
        PARTITION BY id_equipo,sede,semana,metodo ORDER BY desfase DESC
    ) AS pos
    FROM lab_pronosticos AS p WHERE desfase<0
), ultimo AS (
    SELECT id_equipo,sede,semana,metodo,desfase,previsto FROM orden WHERE pos=1
)
SELECT metodo, COUNT(*) AS filas,SUM(previsto) AS previsto FROM ultimo
WHERE sede='Norte' AND semana>=17 GROUP BY metodo ORDER BY metodo;
WITH ultimo AS (
    SELECT p.* FROM lab_pronosticos AS p
    WHERE p.desfase<0 AND NOT EXISTS (
        SELECT 1 FROM lab_pronosticos AS q
        WHERE q.id_equipo=p.id_equipo AND q.sede=p.sede AND q.semana=p.semana
          AND q.metodo=p.metodo AND q.desfase<0 AND q.desfase>p.desfase
    )
)
SELECT metodo, COUNT(*) AS filas,SUM(previsto) AS previsto FROM ultimo
WHERE sede='Norte' AND semana>=17 GROUP BY metodo ORDER BY metodo;
