-- Instala el procedimiento en la misma base. Una ejecución confirma un lote.
CREATE OR ALTER PROCEDURE dbo.publicar_sol12 @lote int, @intento varchar(64)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    BEGIN TRY
        BEGIN TRANSACTION;
        DECLARE @marca int, @desde int, @hasta int, @filas int, @suma int;
        SELECT @marca=ultimo_id FROM dbo.control_sol12 WITH (UPDLOCK,HOLDLOCK) WHERE flujo=1;
        SELECT @desde=desde_id,@hasta=hasta_id,@filas=filas,@suma=suma_kwh
        FROM dbo.lab_catalogo_sol WHERE lote=@lote;
        IF @marca IS NULL OR @desde IS NULL OR @filas<>@hasta-@desde+1
            THROW 51001, 'Revisar catálogo y control inicial.', 1;
        SELECT id_evento,lote,instante,id_planta,dia,estado,kwh INTO #recibido
        FROM dbo.entrada_sol12 WHERE intento=@intento AND lote=@lote;
        IF (SELECT COUNT(*) FROM #recibido)<>@filas
           OR (SELECT COUNT(DISTINCT id_evento) FROM #recibido)<>@filas
           OR (SELECT SUM(kwh) FROM #recibido)<>@suma
           OR EXISTS (SELECT 1 FROM #recibido e WHERE id_evento NOT BETWEEN @desde AND @hasta
               OR dia NOT BETWEEN 1 AND 28 OR estado NOT IN ('Valida','Anulada')
               OR kwh<0 OR (estado='Anulada' AND kwh<>0)
               OR NOT EXISTS (SELECT 1 FROM dbo.lab_plantas p WHERE p.id_planta=e.id_planta))
            THROW 51002, 'El lote no supera los controles de entrada.', 1;
        IF @hasta<=@marca
        BEGIN
            IF EXISTS (SELECT * FROM #recibido EXCEPT
                SELECT id_evento,lote,instante,id_planta,dia,estado,kwh FROM dbo.historial_sol12 WHERE lote=@lote)
                THROW 51003, 'Un evento confirmado tiene otro contenido.', 1;
        END
        ELSE
        BEGIN
            IF @desde<>@marca+1 THROW 51004, 'Hay un salto en la secuencia.', 1;
            INSERT dbo.historial_sol12(id_evento,lote,instante,id_planta,dia,estado,kwh)
            SELECT id_evento,lote,instante,id_planta,dia,estado,kwh FROM #recibido;
            UPDATE dbo.control_sol12 SET ultimo_id=@hasta WHERE flujo=1;
        END;
        COMMIT;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT>0 ROLLBACK;
        THROW;
    END CATCH
END;
