-- MP-083 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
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
)
-- Para el hecho de cierre, sustituye la siguiente consulta por SELECT * FROM detalle.
SELECT clase_da,SUM(importe) AS importe,SUM(cobrado) AS cobrado,SUM(saldo) AS saldo,
       SUM(exigible) AS exigible,SUM(vencido-exigible) AS bloqueado
FROM detalle GROUP BY clase_da ORDER BY clase_da;
