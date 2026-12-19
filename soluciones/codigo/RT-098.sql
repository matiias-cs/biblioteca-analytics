WITH dias AS (
    SELECT fecha,COUNT(*) AS salidas,
           SUM(CASE WHEN estado='Cancelada' THEN 1 ELSE 0 END) AS bajas
    FROM lab_salidas GROUP BY fecha
), sem AS (
    SELECT fecha AS fin,
      MIN(fecha) OVER (ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS inicio,
      COUNT(*) OVER (ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS dias,
      SUM(bajas) OVER (ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS canceladas,
      SUM(salidas) OVER (ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS programadas
    FROM dias
), puestos AS (
    SELECT *,DENSE_RANK() OVER (ORDER BY 1.0*canceladas/NULLIF(programadas,0) DESC) AS lugar
    FROM sem WHERE dias=7
)
SELECT inicio,fin,canceladas,programadas FROM puestos WHERE lugar=1 ORDER BY fin;
