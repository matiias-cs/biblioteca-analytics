-- SQL para Azure Databricks. Usa un esquema de práctica aislado y vacío.
-- Requiere la vista temporal cabeceras_lote, creada según la guía de Racimo.
-- Ejecuta por bloques en la misma sesión. La simulación local no requiere Delta.
CREATE TABLE IF NOT EXISTS racimo_envios_practica_15 (
  id_envio INT NOT NULL, dia INT NOT NULL, id_finca INT NOT NULL, lote INT NOT NULL
) USING DELTA;

-- Ejecuta esta validación antes de cada carga. Continúa solo si todas pasan.
SELECT assert_true(COUNT(*) = 84 AND COUNT(DISTINCT id_envio) = 84
                   AND COUNT(DISTINCT lote) = 1 AND COUNT(lote) = 84
                   AND COUNT(id_finca) = 84 AND COUNT(dia) = 84,
                   'Revisar claves o cabeceras incompletas')
FROM cabeceras_lote;

SELECT assert_true(COUNT(*) = 0, 'Hay una clave con datos diferentes')
FROM cabeceras_lote AS s
JOIN racimo_envios_practica_15 AS t ON t.id_envio = s.id_envio
WHERE t.dia <> s.dia OR t.id_finca <> s.id_finca OR t.lote <> s.lote;

-- Una sola ejecución a la vez y con la huella completa del lote ya verificada.
-- Esta tabla solo tiene cabeceras. No detecta por sí sola cambios en las bandejas.
MERGE INTO racimo_envios_practica_15 AS t
USING cabeceras_lote AS s
ON t.id_envio = s.id_envio
WHEN NOT MATCHED THEN INSERT (id_envio, dia, id_finca, lote)
VALUES (s.id_envio, s.dia, s.id_finca, s.lote);

SELECT lote, COUNT(*) AS filas, COUNT(DISTINCT id_envio) AS claves
FROM racimo_envios_practica_15 GROUP BY lote ORDER BY lote;

DESCRIBE HISTORY racimo_envios_practica_15 LIMIT 5;
