-- Alternativa a Data Factory. Usa una entrada limpia con un identificador nuevo por ejecución.
-- Se puede repetir para comprobar que el historial permanece estable.
DECLARE @lote int=1, @intento varchar(64)=CONVERT(varchar(64),NEWID());
WHILE @lote<=5
BEGIN
    INSERT dbo.entrada_sol12(intento,id_evento,lote,instante,id_planta,dia,estado,kwh)
    SELECT @intento,id_evento,lote,instante,id_planta,dia,estado,kwh
    FROM dbo.lab_registro_sol WHERE lote=@lote;
    EXEC dbo.publicar_sol12 @lote=@lote, @intento=@intento;
    SELECT @lote AS lote, ultimo_id, (SELECT SUM(importe) FROM dbo.resumen_sol12) AS importe
    FROM dbo.control_sol12;
    SET @lote=@lote+1;
END;
EXEC dbo.publicar_sol12 @lote=5, @intento=@intento;
SELECT * FROM dbo.resumen_sol12 ORDER BY zona;
