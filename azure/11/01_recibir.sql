-- T-SQL. Ejecutar una sola vez en una base de práctica con la carga 11.
-- Se supone el esquema dbo. No reemplaza objetos previos.
SET XACT_ABORT ON;
BEGIN TRANSACTION;
CREATE TABLE dbo.az11_etapa (
    corrida varchar(64) NOT NULL,
    semana int NOT NULL CHECK (semana BETWEEN 1 AND 4),
    id_retorno int NOT NULL,
    id_giro int NOT NULL,
    dia_regreso int NOT NULL CHECK (dia_regreso BETWEEN 1 AND 28),
    aptas int NOT NULL CHECK (aptas >= 0),
    rotas int NOT NULL CHECK (rotas >= 0),
    PRIMARY KEY(corrida, id_retorno),
    CHECK(semana = 1 + (dia_regreso - 1) / 7),
    CHECK(aptas + rotas > 0)
);
CREATE TABLE dbo.az11_actual (
    unico int NOT NULL PRIMARY KEY CHECK (unico=1),
    corrida varchar(64) NULL
);
INSERT INTO dbo.az11_actual(unico, corrida) VALUES (1, NULL);
COMMIT TRANSACTION;
