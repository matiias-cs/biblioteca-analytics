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
SELECT DISTINCT e.dia,e.formato FROM entrada e
WHERE e.dia<>23 AND NOT EXISTS (
 SELECT 1 FROM lab_remesas m WHERE m.dia=e.dia AND m.formato=e.formato
);
WITH entrada AS (
  SELECT 1 AS formato,folio,dia,id_sede,desde_min/30 AS inicio,minutos/30 AS duracion,
      soles*100 AS centimos,estado,'SinDato' AS canal
  FROM lab_agenda_v1
  UNION ALL
  SELECT 2,codigo,dia,oficina,inicio_bloque,bloques,centimos,
      CASE situacion WHEN 'OK' THEN 'Usada' WHEN 'F' THEN 'Ausente'
        WHEN 'X' THEN 'Anulada' ELSE 'Desconocido' END,canal
  FROM lab_agenda_v2
), por_dia AS (
 SELECT dia,formato,COUNT(*) AS filas,SUM(centimos) AS monto
 FROM entrada WHERE dia<>23 GROUP BY dia,formato
)
SELECT m.dia,COALESCE(p.filas,0) AS leidas,COALESCE(p.monto,0) AS observado,
 COALESCE(p.filas,0)-m.filas AS dif_filas, COALESCE(p.monto,0)-m.total_cent AS dif_cent
FROM lab_remesas m LEFT JOIN por_dia p ON p.dia=m.dia AND p.formato=m.formato
ORDER BY m.dia;
