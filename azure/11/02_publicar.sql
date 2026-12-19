-- Script de Azure Data Factory, tipo NonQuery.
-- Parámetro de entrada corrida de tipo String, valor dinámico @pipeline().RunId.
-- En un editor SQL, declarar primero @corrida varchar(64) con el ID de la prueba.
-- Se ejecuta al terminar todas las copias. Un solo proceso publica a la vez.
SET XACT_ABORT ON;
BEGIN TRANSACTION;
IF (SELECT COUNT(*) FROM dbo.lab_control_lago) <> 4 OR EXISTS (
    SELECT 1 FROM dbo.lab_control_lago AS c
    LEFT JOIN (
        SELECT semana, COUNT(*) AS filas, SUM(aptas) AS aptas, SUM(rotas) AS rotas
        FROM dbo.az11_etapa WHERE corrida=@corrida GROUP BY semana
    ) AS d ON c.semana=d.semana
    WHERE d.semana IS NULL OR d.filas<>c.filas OR d.aptas<>c.aptas OR d.rotas<>c.rotas
)
BEGIN
    ROLLBACK TRANSACTION;
    THROW 51011, 'Falta una semana o las cantidades no coinciden.', 1;
END;
-- El CSV consolidado cargado en lab_retornos es el patrón de este ensayo.
-- En una operación real se necesita un control independiente de la fuente.
IF EXISTS (
    SELECT id_retorno, id_giro, dia_regreso, aptas, rotas
    FROM dbo.az11_etapa WHERE corrida=@corrida
    EXCEPT
    SELECT id_retorno, id_giro, dia_regreso, aptas, rotas FROM dbo.lab_retornos
) OR EXISTS (
    SELECT id_retorno, id_giro, dia_regreso, aptas, rotas FROM dbo.lab_retornos
    EXCEPT
    SELECT id_retorno, id_giro, dia_regreso, aptas, rotas
    FROM dbo.az11_etapa WHERE corrida=@corrida
)
BEGIN
    ROLLBACK TRANSACTION;
    THROW 51012, 'No coincide el contenido a nivel de retorno.', 1;
END;
UPDATE dbo.az11_actual SET corrida=@corrida WHERE unico=1;
IF @@ROWCOUNT <> 1
BEGIN
    ROLLBACK TRANSACTION;
    THROW 51013, 'No se encontro la fila de control.', 1;
END;
COMMIT TRANSACTION;
