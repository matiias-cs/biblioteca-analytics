WITH flujo AS (
  SELECT id_mov,id_pulsera,lote,minuto, CASE WHEN tipo='Compra' THEN soles WHEN tipo='Reembolso' THEN -soles ELSE 0 END AS neto
  FROM lab_movimientos
)
SELECT p.pase,COUNT(*) AS filas,SUM(f.neto) AS neto
FROM flujo f JOIN lab_pulseras p ON f.id_pulsera=p.id_pulsera
GROUP BY p.pase ORDER BY p.pase;
