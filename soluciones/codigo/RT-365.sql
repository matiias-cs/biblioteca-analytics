-- Grupo 16. Consulta de control para SQL Server o PostgreSQL.
WITH directo AS (
    SELECT o.semana, SUM(o.bruto_cent) AS ingenuo
    FROM lab_partes_rp AS o
    LEFT JOIN lab_piezas_rp AS p ON p.orden = o.orden
    LEFT JOIN lab_depositos_rp AS d ON d.orden = o.orden
    GROUP BY o.semana
), piezas AS (
    SELECT orden, SUM(pieza_cent) AS coste FROM lab_piezas_rp GROUP BY orden
), caja AS (
    SELECT orden, SUM(abono_cent) AS cobro FROM lab_depositos_rp GROUP BY orden
), correcto AS (
    SELECT o.semana, SUM(o.bruto_cent) AS bruto_cent,
           SUM(COALESCE(p.coste, 0)) AS coste, SUM(COALESCE(c.cobro, 0)) AS cobro
    FROM lab_partes_rp AS o
    LEFT JOIN piezas AS p ON p.orden = o.orden
    LEFT JOIN caja AS c ON c.orden = o.orden
    GROUP BY o.semana
)
-- Añade b.coste y b.cobro al SELECT para revisar esas dos fuentes.
SELECT b.semana, a.ingenuo, b.bruto_cent, a.ingenuo - b.bruto_cent AS inflado
FROM directo AS a JOIN correcto AS b ON b.semana = a.semana
ORDER BY b.semana;
