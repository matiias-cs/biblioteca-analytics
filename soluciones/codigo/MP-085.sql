-- MP-085 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
WITH abonos AS (
    SELECT doc, SUM(CASE WHEN dia<=60 THEN monto ELSE 0 END) AS previo,
           SUM(CASE WHEN dia>60 THEN monto ELSE 0 END) AS flujo,SUM(monto) AS pagado
    FROM lab_pagos_da WHERE dia<=90 GROUP BY doc
)
SELECT s.zona_da,
       SUM(CASE WHEN f.emision<=60 THEN f.importe-COALESCE(p.previo,0) ELSE 0 END) AS inicio,
       SUM(CASE WHEN f.emision>60 THEN f.importe ELSE 0 END) AS nuevas,
       SUM(COALESCE(p.flujo,0)) AS cobros,SUM(f.importe-COALESCE(p.pagado,0)) AS cierre
FROM lab_facturas_da f JOIN lab_socios_da s ON s.socio=f.socio
LEFT JOIN abonos p ON p.doc=f.doc
WHERE f.emision<=90 GROUP BY s.zona_da ORDER BY s.zona_da;
