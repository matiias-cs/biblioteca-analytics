SELECT c.origen, COUNT(*) AS cuentas, COUNT(k.id_cuenta) AS activas,
       COALESCE(SUM(k.mrr), 0) AS mrr
FROM lab_cuentas AS c
LEFT JOIN lab_contratos AS k
  ON k.id_cuenta = c.id_cuenta AND k.cierre = '2026-09-30'
GROUP BY c.origen
ORDER BY c.origen;
