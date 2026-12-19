WITH orden AS (
    SELECT o.*, ROW_NUMBER() OVER (
        PARTITION BY id_visita ORDER BY minuto DESC, id_opinion DESC
    ) AS pos
    FROM lab_opiniones o
), foto AS (
    SELECT v.*, o.estado, o.nota,
           CASE WHEN o.estado='Enviada' THEN 1 ELSE 0 END AS valida,
           CASE WHEN o.nota>=4 THEN 1 ELSE 0 END AS alta
    FROM lab_visitas v LEFT JOIN orden o
        ON v.id_visita=o.id_visita AND o.pos=1
), semanas AS (
    SELECT 1+(dia-1)/7 AS semana, SUM(valida) AS v, SUM(alta) AS a
    FROM foto GROUP BY 1+(dia-1)/7
), ventanas AS (
    SELECT semana,
           SUM(v) OVER (ORDER BY semana ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS validas,
           SUM(a) OVER (ORDER BY semana ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS altas,
           COUNT(*) OVER (ORDER BY semana ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS n
    FROM semanas
)
SELECT semana,validas,altas FROM ventanas WHERE n=3 ORDER BY semana;
