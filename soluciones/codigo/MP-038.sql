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
), niveles AS (
 SELECT g.id_sede,g.dia,g.bloque,g.aforo,COUNT(v.folio) AS ocupados
 FROM malla g LEFT JOIN validas v
 ON v.id_sede=g.id_sede AND v.dia=g.dia AND v.estado='Usada'
 AND g.bloque>=v.inicio AND g.bloque<v.inicio+v.duracion
 GROUP BY g.id_sede,g.dia,g.bloque,g.aforo
), cobros AS (
 SELECT id_sede,SUM(cobro) AS cobro FROM validas GROUP BY id_sede
), sala AS (
 SELECT id_sede,SUM(ocupados) AS ocupados,SUM(aforo) AS capacidad,
 SUM(CASE WHEN ocupados>aforo THEN 1 ELSE 0 END) AS alertas,
 SUM(CASE WHEN ocupados>aforo THEN ocupados-aforo ELSE 0 END) AS exceso FROM niveles GROUP BY id_sede
)
SELECT s.id_sede,c.cobro,s.ocupados,s.capacidad,s.alertas,s.exceso
FROM sala s JOIN cobros c ON c.id_sede=s.id_sede ORDER BY s.id_sede;
