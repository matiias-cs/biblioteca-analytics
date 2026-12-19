-- Ejecuta primero sin el indice propuesto y conserva el plan.
SELECT v.sala, COUNT(*) AS visitas,
       COUNT(CASE WHEN o.estado='Enviada' THEN 1 END) AS validas,
       COUNT(CASE WHEN o.nota>=4 THEN 1 END) AS altas
FROM dbo.lab_visitas AS v OUTER APPLY (
    SELECT TOP (1) op.estado, op.nota
    FROM dbo.lab_opiniones AS op
    WHERE op.id_visita=v.id_visita
    ORDER BY op.minuto DESC,op.id_opinion DESC
) AS o
WHERE v.dia=56
GROUP BY v.sala ORDER BY v.sala;

-- En tu base de practica puedes crear el indice una sola vez.
-- CREATE INDEX ix_prisma_ultima ON dbo.lab_opiniones
-- (id_visita, minuto DESC, id_opinion DESC) INCLUDE (estado, nota);
-- Repite el SELECT y compara tambien con el periodo completo.
