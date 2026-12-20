-- La última fuente marca la hora
-- Grupo 13. Consulta de lectura para SQL Server o PostgreSQL.
WITH intentos AS (
    SELECT a.dia, a.fuente, a.intento, a.fin_min,
           CASE WHEN a.estado = 'OK' AND a.leidas = c.filas
                     AND a.suma_cent = c.total_cent THEN 1 ELSE 0 END AS aprobado,
           ROW_NUMBER() OVER (
               PARTITION BY a.dia, a.fuente ORDER BY a.intento DESC
           ) AS posicion
    FROM lab_intentos_mu AS a
    JOIN lab_contrato_mu AS c ON c.dia = a.dia AND c.fuente = a.fuente
), fuentes AS (
    SELECT c.dia, c.fuente, COUNT(i.intento) AS intentos,
           MIN(CASE WHEN i.aprobado = 1 THEN i.fin_min END) AS fin,
           MIN(CASE WHEN i.aprobado = 1 THEN i.intento END) AS primer_numero,
           MAX(CASE WHEN i.posicion = 1 THEN i.aprobado ELSE 0 END) AS ultimo_ok
    FROM lab_contrato_mu AS c
    LEFT JOIN intentos AS i ON c.dia = i.dia AND c.fuente = i.fuente
    GROUP BY c.dia, c.fuente
), cierres AS (
    SELECT dia, (dia - 1) / 7 + 1 AS semana,
           CASE WHEN COUNT(fin) = 3 THEN MAX(fin) END AS listo,
           CASE WHEN SUM(ultimo_ok) = 3 THEN 1 ELSE 0 END AS ultimos
    FROM fuentes
    GROUP BY dia
)
SELECT semana,
       SUM(CASE WHEN listo <= 60 THEN 1 ELSE 0 END) AS puntuales,
       SUM(CASE WHEN listo > 60 THEN 1 ELSE 0 END) AS demorados,
       SUM(CASE WHEN listo IS NULL THEN 1 ELSE 0 END) AS incompletos,
       SUM(CASE WHEN listo > 60 THEN listo - 60 ELSE 0 END) AS retraso
FROM cierres
GROUP BY semana
ORDER BY semana;
