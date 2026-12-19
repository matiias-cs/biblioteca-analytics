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
)
SELECT sede,fecha,oferta,noches,oferta-noches AS libres,bruto,
       bruto-neto AS comision,neto,
       CASE WHEN oferta=0 THEN 'Cierre'
            WHEN noches=0 THEN 'Vacia'
            WHEN noches=oferta THEN 'Completa'
            ELSE 'Parcial' END AS situacion
FROM dia ORDER BY sede,fecha;
