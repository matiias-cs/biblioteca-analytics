-- A quién le toca el último céntimo
-- Grupo 13. Consulta de lectura para SQL Server o PostgreSQL.
WITH cobro AS (
    SELECT id_ruta, SUM(peaje_cent) AS peajes FROM lab_peajes GROUP BY id_ruta
), pesos AS (
    SELECT b.id_bulto, b.id_ruta, b.cuenta_mu, b.flete_cent, b.kg,
           CAST(r.fijo_cent AS BIGINT) + COALESCE(c.peajes, 0) AS costo,
           CAST(SUM(CAST(b.kg AS BIGINT)) OVER (PARTITION BY b.id_ruta) AS BIGINT) AS peso_total
    FROM lab_bultos AS b
    JOIN lab_recorridos AS r ON r.id_ruta = b.id_ruta
    LEFT JOIN cobro AS c ON c.id_ruta = b.id_ruta
), cuotas AS (
    SELECT *, (costo * kg) / NULLIF(peso_total, 0) AS cuota,
              (costo * kg) % NULLIF(peso_total, 0) AS residuo
    FROM pesos
), ordenadas AS (
    SELECT *, costo - SUM(cuota) OVER (PARTITION BY id_ruta) AS faltan,
           ROW_NUMBER() OVER (PARTITION BY id_ruta ORDER BY residuo DESC, id_bulto) AS orden
    FROM cuotas
), reparto AS (
    SELECT *, CASE WHEN orden <= faltan THEN 1 ELSE 0 END AS extra
    FROM ordenadas
), revisado AS (
    SELECT *, SUM(cuota + extra) OVER (PARTITION BY id_ruta) AS control_costo
    FROM reparto
)
-- Si algún viaje no cuadra se bloquea toda la salida.
SELECT cuenta_mu, COUNT(*) AS bultos, SUM(cuota + extra) AS asignado,
       SUM(extra) AS centavo, SUM(flete_cent - cuota - extra) AS saldo
FROM revisado
WHERE NOT EXISTS (
    SELECT 1 FROM revisado WHERE control_costo <> costo OR peso_total <= 0 OR kg <= 0
)
GROUP BY cuenta_mu
ORDER BY cuenta_mu;
