WITH orden AS (
    SELECT p.*, ROW_NUMBER() OVER (
        PARTITION BY id_equipo,sede,semana,metodo ORDER BY desfase DESC
    ) AS pos
    FROM lab_pronosticos AS p WHERE desfase<0
), ultimo AS (
    SELECT id_equipo,sede,semana,metodo,desfase,previsto FROM orden WHERE pos=1
), base AS (
    SELECT u.*,s.demanda,s.especial,e.familia,e.costo_falta,e.costo_sobra,
           u.previsto-s.demanda AS error_n
    FROM ultimo AS u
    JOIN lab_solicitudes AS s ON s.id_equipo=u.id_equipo AND s.sede=u.sede AND s.semana=u.semana
    JOIN lab_equipos AS e ON e.id_equipo=u.id_equipo
), detalle AS (
    SELECT *,CASE WHEN error_n<0 THEN -error_n*costo_falta ELSE error_n*costo_sobra END AS costo
    FROM base
)
SELECT metodo,COUNT(*) AS filas,SUM(demanda) AS demanda,SUM(previsto) AS previsto,
       SUM(error_n) AS sesgo,SUM(ABS(error_n)) AS absoluto,SUM(costo) AS costo
FROM detalle GROUP BY metodo ORDER BY metodo;
