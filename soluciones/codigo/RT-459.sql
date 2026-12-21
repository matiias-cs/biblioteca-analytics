-- RT-459 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
WITH pagos AS (
    SELECT doc, SUM(monto) AS cobrado
    FROM lab_pagos_da WHERE dia <= 90 GROUP BY doc
), documentos AS (
    SELECT f.doc,f.socio,f.importe,f.vence,f.disputa,
           COALESCE(p.cobrado,0) AS cobrado,f.importe-COALESCE(p.cobrado,0) AS saldo
    FROM lab_facturas_da f LEFT JOIN pagos p ON p.doc=f.doc
    WHERE f.emision <= 90
), detalle AS (
    SELECT d.*,s.zona_da,s.clase_da,
           CASE WHEN vence < 90 THEN saldo ELSE 0 END AS vencido,
           CASE WHEN vence < 90 AND disputa=0 THEN saldo ELSE 0 END AS exigible
    FROM documentos d JOIN lab_socios_da s ON s.socio=d.socio
), por_socio AS (
    SELECT s.socio,s.zona_da,s.clase_da,s.limite,COUNT(d.doc) AS docs,
           COALESCE(SUM(d.saldo),0) AS saldo,COALESCE(SUM(d.exigible),0) AS exigible
    FROM lab_socios_da s LEFT JOIN detalle d ON d.socio=s.socio
    GROUP BY s.socio,s.zona_da,s.clase_da,s.limite
)
-- Control interno. Para la vista externa añade HAVING COUNT(*) >= 7 y omite ORDER BY.
SELECT 10*zona_da+clase_da AS celda,COUNT(*) AS socios,SUM(saldo) AS saldo
FROM por_socio WHERE saldo>0 GROUP BY zona_da,clase_da ORDER BY celda;
