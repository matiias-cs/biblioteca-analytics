-- Grupo 16. Consulta de control para SQL Server o PostgreSQL.
WITH caja AS (
    SELECT orden, SUM(abono_cent) AS cobro FROM lab_depositos_rp GROUP BY orden
), actividad AS (
    SELECT p.id_sucursal, p.semana, COUNT(*) AS filas, SUM(p.bruto_cent) AS bruto_cent,
           SUM(p.coste_cent) AS coste_cent, SUM(COALESCE(c.cobro, 0)) AS cobro
    FROM lab_partes_rp AS p
    LEFT JOIN caja AS c ON p.orden = c.orden
    GROUP BY p.id_sucursal, p.semana
)
SELECT s.id_sucursal, SUM(COALESCE(a.filas, 0)) AS filas,
       SUM(COALESCE(a.bruto_cent, 0)) AS bruto_cent,
       SUM(COALESCE(a.coste_cent, 0)) AS coste_cent,
       SUM(COALESCE(a.cobro, 0)) AS cobro,
       SUM(m.meta_ordenes) AS meta_ordenes
FROM lab_sedes_rp AS s
JOIN lab_metas_rp AS m ON m.id_sucursal = s.id_sucursal
LEFT JOIN actividad AS a ON a.id_sucursal = s.id_sucursal AND a.semana = m.semana
GROUP BY s.id_sucursal
ORDER BY s.id_sucursal;
