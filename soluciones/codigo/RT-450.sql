-- RT-450 · PostgreSQL o SQL Server. Carga primero el grupo 19 en una base de práctica.
WITH fila AS (
    SELECT c.*,p.precio-2*c.oferta AS tarifa,p.coste,p.rescate,
           CASE WHEN c.hechas<c.demanda THEN c.hechas ELSE c.demanda END AS servidas
    FROM lab_cocina_ba c JOIN lab_platos_ba p ON p.plato=c.plato
), diario AS (
    SELECT local_ba,dia,SUM(demanda) AS demanda,SUM(hechas) AS hechas,
           SUM(servidas) AS servidas,SUM(demanda-servidas) AS faltan,SUM(hechas-servidas) AS sobran,
           SUM((servidas-devueltas)*tarifa+(hechas-servidas)*rescate-hechas*coste) AS aporte
    FROM fila GROUP BY local_ba,dia
), jornadas AS (
    SELECT d.*,d.aporte-l.fijo AS resultado,1+(dia-1)/7 AS semana
    FROM diario d JOIN lab_locales_ba l ON l.local_ba=d.local_ba
), ventanas AS (
    SELECT local_ba,dia,
      SUM(resultado) OVER(PARTITION BY local_ba ORDER BY dia ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS siete,
      COUNT(*) OVER(PARTITION BY local_ba ORDER BY dia ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS dias
    FROM jornadas
), peores AS (
    SELECT *,ROW_NUMBER() OVER(PARTITION BY local_ba ORDER BY siete,dia) AS puesto
    FROM ventanas WHERE dias=7
)
SELECT local_ba,dia,siete FROM peores WHERE puesto=1 ORDER BY local_ba;
