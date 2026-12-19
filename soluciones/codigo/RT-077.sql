WITH aprobados AS (
    SELECT id_matricula, modulo, MIN(minuto) AS primero
    FROM lab_intentos
    WHERE valido=1 AND minuto>=0 AND minuto<40320 AND nota>=70
    GROUP BY id_matricula,modulo
), certificados AS (
    SELECT id_matricula,MAX(primero) AS minuto_cert
    FROM aprobados GROUP BY id_matricula HAVING COUNT(*)=4
), semanas AS (
    SELECT 1 AS semana UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4
), altas AS (
    SELECT s.semana,COUNT(c.id_matricula) AS nuevas
    FROM semanas AS s LEFT JOIN certificados AS c
      ON c.minuto_cert >= (s.semana-1)*10080 AND c.minuto_cert < s.semana*10080
    GROUP BY s.semana
)
SELECT semana,nuevas,SUM(nuevas) OVER (ORDER BY semana ROWS UNBOUNDED PRECEDING) AS acumuladas
FROM altas ORDER BY semana;
