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
), alternativas AS (
    SELECT familia,metodo,SUM(previsto) AS unidades,SUM(costo) AS costo,
           SUM(CASE WHEN error_n<0 THEN -error_n ELSE 0 END) AS faltantes
    FROM detalle WHERE semana>=17 GROUP BY familia,metodo
)
SELECT a.metodo AS audio,c.metodo AS camara,l.metodo AS luz,
       a.unidades+c.unidades+l.unidades AS unidades,
       a.costo+c.costo+l.costo AS costo,
       a.faltantes+c.faltantes+l.faltantes AS faltantes
FROM alternativas a CROSS JOIN alternativas c CROSS JOIN alternativas l
WHERE a.familia='Audio' AND c.familia='Camara' AND l.familia='Luz'
ORDER BY costo,unidades,a.metodo,c.metodo,l.metodo;
