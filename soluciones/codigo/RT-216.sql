WITH entrada AS (
  SELECT 1 AS formato,folio,dia,id_sede,desde_min/30 AS inicio,minutos/30 AS duracion,
      soles*100 AS centimos,estado,'SinDato' AS canal
  FROM lab_agenda_v1
  UNION ALL
  SELECT 2,codigo,dia,oficina,inicio_bloque,bloques,centimos,
      CASE situacion WHEN 'OK' THEN 'Usada' WHEN 'F' THEN 'Ausente'
        WHEN 'X' THEN 'Anulada' ELSE 'Desconocido' END,canal
  FROM lab_agenda_v2
), reglas AS (
 SELECT t.*,
   CASE WHEN e.id_sede IS NULL THEN 1 ELSE 0 END AS sede_mal,
   CASE WHEN t.estado IN ('Usada','Anulada','Ausente') THEN 0 ELSE 1 END AS estado_mal,
   CASE WHEN t.inicio>=0 AND t.duracion>0 AND t.inicio+t.duracion<=16 THEN 0 ELSE 1 END AS tiempo_mal,
   CASE WHEN t.centimos>0 THEN 0 ELSE 1 END AS monto_mal
 FROM entrada t LEFT JOIN lab_espacios e ON e.id_sede=t.id_sede
), evaluada AS (
 SELECT *,sede_mal+estado_mal+tiempo_mal+monto_mal AS errores FROM reglas
), caso AS (
 SELECT 'Original' AS escenario,* FROM evaluada WHERE dia=16
 UNION ALL SELECT 'Copia',* FROM evaluada WHERE dia=16 AND folio<>357
 UNION ALL SELECT 'Copia',* FROM evaluada WHERE dia=16 AND folio=379
)
SELECT escenario,COUNT(*) AS filas,SUM(centimos) AS tarifa,COUNT(DISTINCT folio) AS claves,
 SUM(CASE WHEN errores<>0 THEN 0 WHEN estado='Usada' THEN centimos
          WHEN estado='Ausente' THEN centimos/2 ELSE 0 END) AS cobro,
 SUM(CASE WHEN errores=0 AND estado='Usada' THEN duracion ELSE 0 END) AS bloques
FROM caso GROUP BY escenario ORDER BY escenario;
