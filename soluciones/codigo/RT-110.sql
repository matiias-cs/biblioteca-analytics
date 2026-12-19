CREATE PROCEDURE dbo.lab_piloto_periodo
    @desde date, @hasta date
AS
BEGIN
    SET NOCOUNT ON;
    IF @desde IS NULL OR @hasta IS NULL OR @hasta<=@desde
    BEGIN
        THROW 50001, 'Intervalo de fechas invalido', 1;
    END;
    SELECT t.zona, COUNT(*) AS dias, SUM(h.rebaja) AS rebajas,
           SUM(h.producidas-h.tempranas-h.finales) AS merma
    FROM dbo.lab_hornadas AS h
    JOIN dbo.lab_tiendas AS t ON t.id_tienda=h.id_tienda
    WHERE t.grupo='Piloto' AND h.etapa='Durante'
      AND h.fecha>=@desde AND h.fecha<@hasta
    GROUP BY t.zona ORDER BY t.zona;
END;
