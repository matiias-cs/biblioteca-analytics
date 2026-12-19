-- Intervalo de lotes completos confirmado por el origen.
SELECT lote,COUNT(*) AS filas,SUM(CASE WHEN tipo='Compra' THEN soles
    WHEN tipo='Reembolso' THEN -soles ELSE 0 END) AS neto
FROM lab_movimientos WHERE lote>4 AND lote<=6 GROUP BY lote ORDER BY lote;
