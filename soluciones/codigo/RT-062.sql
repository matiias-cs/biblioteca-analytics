WITH intensidad AS (
    SELECT c.id_cuenta, COUNT(k.cierre) AS meses,
       SUM(CASE WHEN k.cierre='2026-09-30' THEN k.mrr ELSE 0 END) AS mrr_final
    FROM lab_cuentas AS c
    LEFT JOIN lab_contratos AS k ON k.id_cuenta=c.id_cuenta
       AND k.cierre BETWEEN '2026-06-30' AND '2026-09-30'
    GROUP BY c.id_cuenta
)
SELECT meses, COUNT(*) AS cuentas, SUM(mrr_final) AS mrr
FROM intensidad GROUP BY meses ORDER BY meses;
