WITH dia AS (
    SELECT c.sede,c.fecha,c.habitaciones-c.bloqueadas AS oferta,
           COUNT(e.id_estancia) AS noches, COALESCE(SUM(e.tarifa),0) AS bruto,
           COALESCE(SUM(e.tarifa *
               CASE e.canal WHEN 'Agencia' THEN 90 WHEN 'Convenio' THEN 95 ELSE 100 END
           ),0)/100 AS neto
    FROM lab_cupos AS c
    LEFT JOIN lab_estancias AS e
      ON e.sede=c.sede AND e.estado='Alojada'
     AND e.llegada<=c.fecha AND c.fecha<e.salida
    GROUP BY c.sede,c.fecha,c.habitaciones,c.bloqueadas
), ventanas AS (
    SELECT sede,fecha,
       SUM(noches) OVER (PARTITION BY sede ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS ocupadas7,
       SUM(oferta) OVER (PARTITION BY sede ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS oferta7,
       COUNT(*) OVER (PARTITION BY sede ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS dias
    FROM dia
), posiciones AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY sede
        ORDER BY 1.0*ocupadas7/NULLIF(oferta7,0) DESC,fecha) AS puesto
    FROM ventanas WHERE dias=7 AND oferta7>0
)
SELECT sede,fecha,ocupadas7,oferta7 FROM posiciones WHERE puesto=1 ORDER BY sede;
