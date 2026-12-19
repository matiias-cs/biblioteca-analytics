WITH limites AS (
    SELECT id_turno, id_parada,
        CASE WHEN inicio_min<0 THEN 0 ELSE inicio_min END AS a,
        CASE WHEN fin_min>480 THEN 480 ELSE fin_min END AS z
    FROM lab_paradas
), previos AS (
    SELECT *, MAX(z) OVER (PARTITION BY id_turno ORDER BY a,z,id_parada
               ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS previo
    FROM limites WHERE a<z
), bloques AS (
    SELECT *, SUM(CASE WHEN previo IS NULL OR a>previo THEN 1 ELSE 0 END)
        OVER (PARTITION BY id_turno ORDER BY a,z,id_parada ROWS UNBOUNDED PRECEDING) AS bloque
    FROM previos
), tramos AS (
    SELECT id_turno,bloque, MAX(z)-MIN(a) AS minutos, SUM(z-a) AS suma
    FROM bloques GROUP BY id_turno,bloque
)
SELECT t.id_turno, COALESCE(SUM(r.minutos),0) AS minutos,
       COALESCE(SUM(r.suma-r.minutos),0) AS duplicados
FROM lab_turnos AS t LEFT JOIN tramos AS r ON r.id_turno=t.id_turno
GROUP BY t.id_turno ORDER BY t.id_turno;
