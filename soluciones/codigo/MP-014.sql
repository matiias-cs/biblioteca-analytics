WITH mejor AS (
  SELECT id_matricula,modulo,MAX(nota) AS nota
  FROM lab_intentos WHERE valido=1 AND minuto>=0 AND minuto<40320
  GROUP BY id_matricula,modulo
), candidatos AS (
  SELECT id_matricula FROM mejor WHERE nota>=70
  GROUP BY id_matricula HAVING COUNT(*)=3
), programa AS (
  SELECT 'Datos' AS modulo UNION ALL SELECT 'SQL'
  UNION ALL SELECT 'Modelo' UNION ALL SELECT 'Informe'
), pendientes AS (
  SELECT c.id_matricula,p.modulo,m.nota
  FROM candidatos AS c CROSS JOIN programa AS p
  LEFT JOIN mejor AS m ON m.id_matricula=c.id_matricula AND m.modulo=p.modulo
  WHERE m.nota IS NULL OR m.nota<70
), ranking AS (
    SELECT *,ROW_NUMBER() OVER (PARTITION BY modulo ORDER BY nota DESC,id_matricula) AS lugar_modulo
    FROM pendientes WHERE nota BETWEEN 65 AND 69
), seleccion AS (
    SELECT *,ROW_NUMBER() OVER (ORDER BY nota DESC,id_matricula) AS turno
    FROM ranking WHERE lugar_modulo<=10
)
SELECT id_matricula,modulo,nota,turno FROM seleccion WHERE turno<=30 ORDER BY turno;
