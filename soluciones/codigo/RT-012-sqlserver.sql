-- Un usuario por fila antes del recuento. El 25 de marzo es elegible.
WITH primero AS (
    SELECT id_usuario, MIN(fecha) AS primer_pago
    FROM lab_eventos WHERE tipo='Pago'
    GROUP BY id_usuario
), cohortes AS (
    SELECT a.id_usuario,a.fuente,
           CASE WHEN p.primer_pago>=a.fecha_alta AND p.primer_pago<DATEADD(day,7,a.fecha_alta)
                THEN 1 ELSE 0 END AS convierte
    FROM lab_altas a LEFT JOIN primero p ON a.id_usuario=p.id_usuario
    WHERE a.fecha_alta<='2026-03-25'
)
SELECT fuente,COUNT(*) AS elegibles,SUM(convierte) AS compradores,
       CAST(100.0*SUM(convierte)/NULLIF(COUNT(*),0) AS DECIMAL(8,2)) AS porcentaje
FROM cohortes GROUP BY fuente ORDER BY fuente;
