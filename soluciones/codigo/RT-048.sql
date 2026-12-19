WITH fotos AS (
    SELECT id_cuenta,
      MAX(CASE WHEN cierre < '2026-08-31' THEN 1 ELSE 0 END) AS previa,
      SUM(CASE WHEN cierre = '2026-08-31' THEN mrr ELSE 0 END) AS agosto,
      SUM(CASE WHEN cierre = '2026-09-30' THEN mrr ELSE 0 END) AS septiembre
    FROM lab_contratos WHERE cierre <= '2026-09-30'
    GROUP BY id_cuenta
), movimientos AS (
    SELECT agosto, septiembre,
      CASE WHEN agosto=0 AND previa=0 THEN 'Primera'
           WHEN agosto=0 THEN 'Regreso'
           WHEN septiembre=0 THEN 'Baja'
           WHEN septiembre>agosto THEN 'Sube'
           WHEN septiembre<agosto THEN 'BajaPlan'
           ELSE 'Igual' END AS tipo
    FROM fotos WHERE agosto>0 OR septiembre>0
)
SELECT tipo, COUNT(*) AS cuentas, SUM(agosto) AS agosto,
       SUM(septiembre) AS septiembre, SUM(septiembre-agosto) AS cambio
FROM movimientos GROUP BY tipo ORDER BY tipo;
