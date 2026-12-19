WITH versiones AS (
  SELECT DISTINCT id_ticket, version, apertura, prioridad, estado
  FROM lab_tickets WHERE carga < '2026-04-01'
), orden AS (
  SELECT *, ROW_NUMBER() OVER
    (PARTITION BY id_ticket ORDER BY version DESC) AS rn
  FROM versiones
), cola AS (
  SELECT id_ticket, apertura, ROW_NUMBER() OVER
    (ORDER BY apertura, id_ticket) AS turno
  FROM orden
  WHERE rn=1 AND prioridad='Alta' AND estado IN ('Abierto','Reabierto')
)
SELECT * FROM cola WHERE turno<=20 ORDER BY turno;
