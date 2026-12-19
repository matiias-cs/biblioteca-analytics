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
), validas AS (
 SELECT *, CASE estado WHEN 'Usada' THEN centimos WHEN 'Ausente' THEN centimos/2 ELSE 0 END AS cobro,
 CASE WHEN estado='Usada' THEN duracion ELSE 0 END AS uso FROM evaluada
 WHERE errores=0
)
-- Vista de consumo para finanzas
SELECT dia,estado,SUM(cobro) AS cobro FROM validas GROUP BY dia,estado ORDER BY dia,estado;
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
), validas AS (
 SELECT *, CASE estado WHEN 'Usada' THEN centimos WHEN 'Ausente' THEN centimos/2 ELSE 0 END AS cobro,
 CASE WHEN estado='Usada' THEN duracion ELSE 0 END AS uso FROM evaluada
 WHERE errores=0
)
-- Vista operativa para recepción
SELECT CONCAT(id_sede,'-',dia) AS clave,
 SUM(CASE WHEN estado='Usada' THEN 1 ELSE 0 END) AS usadas,SUM(uso) AS bloques
FROM validas GROUP BY id_sede,dia ORDER BY id_sede,dia;
