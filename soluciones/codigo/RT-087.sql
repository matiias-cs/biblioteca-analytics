WITH serie AS (
    SELECT id_matricula,modulo,nota,
           ROW_NUMBER() OVER (PARTITION BY id_matricula,modulo ORDER BY minuto,id_intento) AS posicion
    FROM lab_intentos
    WHERE valido=1 AND minuto>=0 AND minuto<40320
), primer_exito AS (
    SELECT id_matricula,modulo,MIN(CASE WHEN nota>=70 THEN posicion END) AS primero
    FROM serie GROUP BY id_matricula,modulo
)
SELECT modulo,
    SUM(CASE WHEN primero=1 THEN 1 ELSE 0 END) AS primer_intento,
    SUM(CASE WHEN primero=2 THEN 1 ELSE 0 END) AS segundo,
    SUM(CASE WHEN primero>=3 THEN 1 ELSE 0 END) AS posteriores,
    SUM(CASE WHEN primero IS NULL THEN 1 ELSE 0 END) AS sin_aprobar
FROM primer_exito GROUP BY modulo ORDER BY modulo;
