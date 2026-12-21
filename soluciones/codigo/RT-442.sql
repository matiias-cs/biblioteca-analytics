-- RT-442 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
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
), orden AS (
    SELECT *,ROW_NUMBER() OVER(PARTITION BY zona_da ORDER BY exigible DESC,socio) AS pos
    FROM por_socio
)
SELECT zona_da,SUM(exigible) AS exigible,
       SUM(CASE WHEN pos<=3 THEN exigible ELSE 0 END) AS tres,
       SUM(CASE WHEN pos>3 THEN exigible ELSE 0 END) AS resto
FROM orden GROUP BY zona_da ORDER BY zona_da;
