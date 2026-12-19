WITH dias AS (
    SELECT fecha, maquina, COUNT(*) AS registros
    FROM lab_turnos
    WHERE fecha >= '2026-09-01' AND fecha < '2026-09-30'
    GROUP BY fecha, maquina
)
SELECT COUNT(*) AS pares, COALESCE(SUM(registros),0) AS filas,
       COALESCE(SUM(CASE WHEN registros<>1 THEN 1 ELSE 0 END),0) AS repetidos,
       COALESCE(SUM(CASE WHEN maquina NOT IN ('M1','M2','M3','M4') THEN 1 ELSE 0 END),0) AS ajenos
FROM dias;
