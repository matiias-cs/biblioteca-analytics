-- Grupo 16. Consulta de control para SQL Server o PostgreSQL.
WITH caja AS (
    SELECT o.orden, o.bruto_cent, COUNT(d.id_abono) AS movimientos,
           COALESCE(SUM(d.abono_cent), 0) AS cobro,
           SUM(CASE WHEN d.abono_cent < 0 THEN 1 ELSE 0 END) AS reversiones
    FROM lab_partes_rp AS o
    LEFT JOIN lab_depositos_rp AS d ON d.orden = o.orden
    GROUP BY o.orden, o.bruto_cent
), clasificada AS (
    SELECT caja.*, CASE WHEN movimientos = 0 THEN 'SinAbono'
                        WHEN cobro < bruto_cent THEN 'Parcial'
                        WHEN cobro > bruto_cent THEN 'Exceso'
                        ELSE 'Exacto' END AS situacion
    FROM caja
)
SELECT situacion, COUNT(*) AS filas, SUM(movimientos) AS movimientos,
       SUM(cobro) AS cobro, SUM(reversiones) AS reversiones
FROM clasificada
GROUP BY situacion
ORDER BY situacion;
