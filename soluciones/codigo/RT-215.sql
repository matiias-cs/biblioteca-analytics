WITH entrada AS (
  SELECT 1 AS formato,folio,dia,id_sede,desde_min/30 AS inicio,minutos/30 AS duracion,
      soles*100 AS centimos,estado,'SinDato' AS canal
  FROM lab_agenda_v1
  UNION ALL
  SELECT 2,codigo,dia,oficina,inicio_bloque,bloques,centimos,
      CASE situacion WHEN 'OK' THEN 'Usada' WHEN 'F' THEN 'Ausente'
        WHEN 'X' THEN 'Anulada' ELSE 'Desconocido' END,canal
  FROM lab_agenda_v2
)
SELECT dia,COUNT(*) AS filas,SUM(duracion) AS solicitados
FROM entrada GROUP BY dia ORDER BY dia;
