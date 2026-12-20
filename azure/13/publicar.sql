-- RT-287. T-SQL para una base de práctica con la carga 13 en dbo.
-- Usa dos sesiones sobre esa base para probar una carrera con el mismo día.
-- La bitácora histórica es fija. Esta tabla demuestra solo el marcador de cierre.
SET XACT_ABORT ON;

-- Preparación. Ejecuta una vez antes de abrir la segunda sesión.
IF OBJECT_ID(N'dbo.lab_publicacion_mu', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.lab_publicacion_mu (
        dia INT NOT NULL PRIMARY KEY,
        listo_min INT NOT NULL,
        confirmado_utc DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
    );
END;

-- Ejecución. Usa 7, luego 7 y luego 8, sin borrar la tabla entre pruebas.
DECLARE @dia INT = 7;
DECLARE @listo INT;
DECLARE @mensaje NVARCHAR(90);
BEGIN TRY
    BEGIN TRANSACTION;
    WITH fuentes AS (
        SELECT c.fuente, MIN(i.fin_min) AS fin
        FROM dbo.lab_contrato_mu AS c
        LEFT JOIN dbo.lab_intentos_mu AS i
          ON i.dia = c.dia AND i.fuente = c.fuente
         AND i.estado = 'OK' AND i.leidas = c.filas AND i.suma_cent = c.total_cent
        WHERE c.dia = @dia AND c.fuente IN ('Rutas', 'Bultos', 'Peajes')
        GROUP BY c.fuente
    )
    SELECT @listo = CASE WHEN COUNT(fin) = 3 THEN MAX(fin) END FROM fuentes;

    IF @listo IS NULL
        SET @mensaje = N'Faltan fuentes válidas';
    ELSE IF EXISTS (
        SELECT 1 FROM dbo.lab_publicacion_mu WITH (UPDLOCK, HOLDLOCK)
        WHERE dia = @dia
    )
        SET @mensaje = N'Ya estaba publicado';
    ELSE
    BEGIN
        INSERT INTO dbo.lab_publicacion_mu (dia, listo_min) VALUES (@dia, @listo);
        SET @mensaje = N'Confirmado';
    END;
    COMMIT TRANSACTION;
    SELECT @dia AS dia, @mensaje AS resultado;
END TRY
BEGIN CATCH
    IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;
    THROW;
END CATCH;
SELECT dia, listo_min, confirmado_utc FROM dbo.lab_publicacion_mu ORDER BY dia;
