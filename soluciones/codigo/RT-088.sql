-- Ejecuta esta definicion como lote independiente en una base de practica.
CREATE VIEW lab_avance_28 AS
WITH modulos AS (
    SELECT id_matricula,modulo,MAX(nota) AS mejor
    FROM lab_intentos WHERE valido=1 AND minuto>=0 AND minuto<40320
    GROUP BY id_matricula,modulo
), personas AS (
    SELECT m.id_matricula,m.grupo,m.modalidad,
           COUNT(i.modulo) AS presentados,
           SUM(CASE WHEN i.mejor>=70 THEN 1 ELSE 0 END) AS aprobados
    FROM lab_matriculas AS m
    LEFT JOIN modulos AS i ON i.id_matricula=m.id_matricula
    GROUP BY m.id_matricula,m.grupo,m.modalidad
)
SELECT grupo,modalidad,COUNT(*) AS inscritos,
       SUM(CASE WHEN presentados>0 THEN 1 ELSE 0 END) AS iniciaron,
       SUM(CASE WHEN aprobados=4 THEN 1 ELSE 0 END) AS certificados
FROM personas GROUP BY grupo,modalidad;
