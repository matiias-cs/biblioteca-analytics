-- PostgreSQL o SQL Server. Usa primero la carga 18 de tu motor.
-- Cuatro escenarios aislados en memoria. La carga original queda intacta.
WITH escenarios AS (
    SELECT n AS escenario FROM (VALUES (0),(1),(2),(3)) e(n)
), copia AS (
    SELECT e.escenario, r.recibo,
           CASE WHEN e.escenario=3 AND r.recibo=2 THEN 999 ELSE r.viaje END AS viaje,
           r.llega, CASE WHEN e.escenario=2 AND r.recibo=2 THEN 6 ELSE r.recibidas END AS recibidas
    FROM lab_recibos_ro r CROSS JOIN escenarios e
    UNION ALL
    SELECT 1, recibo, viaje, llega, recibidas FROM lab_recibos_ro WHERE recibo=1
), duplicados AS (
    SELECT escenario, COUNT(*)-COUNT(DISTINCT recibo) AS copias FROM copia GROUP BY escenario
), unicos AS (
    SELECT DISTINCT escenario,recibo,viaje,llega,recibidas FROM copia
), control AS (
    SELECT u.escenario,u.viaje,MAX(v.enviadas) AS enviadas,
           SUM(u.recibidas) AS recibidas,
           SUM(CASE WHEN v.viaje IS NULL THEN 1 ELSE 0 END) AS huerfanos
    FROM unicos u LEFT JOIN lab_viajes_ro v ON v.viaje=u.viaje
    GROUP BY u.escenario,u.viaje
)
SELECT d.escenario,d.copias,SUM(c.huerfanos) AS huerfanos,
       SUM(CASE WHEN c.recibidas>c.enviadas THEN 1 ELSE 0 END) AS excesos
FROM duplicados d JOIN control c ON c.escenario=d.escenario
GROUP BY d.escenario,d.copias ORDER BY d.escenario;
