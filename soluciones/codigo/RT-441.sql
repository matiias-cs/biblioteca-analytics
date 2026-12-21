-- RT-441 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
-- Simula dos copias sin modificar la base.
WITH datos AS (
    SELECT 1+(abono-1)/100 AS bloque, monto FROM lab_pagos_da
)
SELECT bloque,COUNT(*) AS abonos,SUM(monto) AS monto,2*SUM(monto) AS doble
FROM datos GROUP BY bloque ORDER BY bloque;
