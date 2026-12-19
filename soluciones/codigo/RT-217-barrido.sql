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
), bloques AS (
 SELECT t.n FROM (VALUES (0),(1),(2),(3),(4),(5),(6),(7),(8),(9),(10),(11),(12),(13),(14),(15)) t(n)
), malla AS (
 SELECT s.id_sede,d.dia,b.n AS bloque,s.aforo
 FROM lab_espacios s CROSS JOIN lab_remesas d CROSS JOIN bloques b
), eventos AS (
 SELECT id_sede,dia,inicio AS bloque,1 AS delta FROM validas WHERE estado='Usada'
 UNION ALL SELECT id_sede,dia,inicio+duracion,-1 FROM validas WHERE estado='Usada'
), cambios AS (
 SELECT id_sede,dia,bloque,SUM(delta) AS delta FROM eventos GROUP BY id_sede,dia,bloque
), niveles AS (
 SELECT m.*,SUM(COALESCE(c.delta,0)) OVER(PARTITION BY m.id_sede,m.dia
   ORDER BY m.bloque ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS ocupados
 FROM malla m LEFT JOIN cambios c ON m.id_sede=c.id_sede AND m.dia=c.dia AND m.bloque=c.bloque
)
SELECT id_sede,MAX(ocupados) AS pico,SUM(CASE WHEN ocupados>aforo THEN 1 ELSE 0 END) AS alertas,
 SUM(CASE WHEN ocupados>aforo THEN ocupados-aforo ELSE 0 END) AS exceso
FROM niveles GROUP BY id_sede ORDER BY id_sede;
