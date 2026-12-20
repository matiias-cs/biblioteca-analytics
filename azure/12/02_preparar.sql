-- Azure SQL Database. Ejecutar una vez tras carga_12_sqlserver.sql con tablas en dbo.
-- Los datos del grupo 12 quedan intactos. Objetos exclusivos para esta práctica.
SET XACT_ABORT ON;
BEGIN TRANSACTION;
CREATE TABLE dbo.entrada_sol12(
    intento varchar(64) NOT NULL, id_evento int NOT NULL, lote int NOT NULL,
    instante int NOT NULL, id_planta int NOT NULL, dia int NOT NULL,
    estado varchar(24) NOT NULL, kwh int NOT NULL
);
CREATE INDEX ix_entrada_sol12 ON dbo.entrada_sol12(intento,lote,id_evento);
CREATE TABLE dbo.historial_sol12(
    id_evento int NOT NULL PRIMARY KEY, lote int NOT NULL, instante int NOT NULL,
    id_planta int NOT NULL, dia int NOT NULL, estado varchar(24) NOT NULL, kwh int NOT NULL
);
CREATE TABLE dbo.control_sol12(
    flujo int NOT NULL PRIMARY KEY CHECK (flujo=1), ultimo_id int NOT NULL
);
INSERT dbo.control_sol12(flujo,ultimo_id) VALUES(1,0);
COMMIT;
GO
CREATE VIEW dbo.resumen_sol12 AS
WITH r AS (
    SELECT id_planta,dia,kwh,estado,ROW_NUMBER() OVER(
        PARTITION BY id_planta,dia ORDER BY id_evento DESC) AS pos
    FROM dbo.historial_sol12
)
SELECT p.zona,COUNT(*) AS claves,
       SUM(CASE WHEN r.estado='Valida' THEN 1 ELSE 0 END) AS vigentes,
       SUM((CASE WHEN r.kwh>p.cupo THEN p.cupo ELSE r.kwh END)*p.tarifa_cent) AS importe
FROM r JOIN dbo.lab_plantas p ON p.id_planta=r.id_planta
WHERE r.pos=1 GROUP BY p.zona;
GO
