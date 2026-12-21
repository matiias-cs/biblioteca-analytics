-- Para la red validada de 12 nodos. El límite evita trayectorias no acotadas.
WITH RECURSIVE etapas(dia, nodo, saltos) AS (
    SELECT dia, nodo, 0 FROM lab_pruebas_am WHERE falla = 1
    UNION ALL
    SELECT e.dia, a.hijo_am, e.saltos + 1
    FROM etapas e JOIN lab_arcos_am a ON e.nodo = a.padre_am
    WHERE e.saltos < 11
), afectados AS (
    SELECT DISTINCT dia, nodo FROM etapas
), estado AS (
    SELECT p.dia, p.nodo, p.falla,
           CASE WHEN a.nodo IS NULL THEN 0 ELSE 1 END AS bloqueo
    FROM lab_pruebas_am p LEFT JOIN afectados a ON p.dia = a.dia AND p.nodo = a.nodo
), calendario AS (
    -- Para Power BI usa también SELECT * FROM calendario como salida de la dimensión.
    SELECT dia, MAX(CASE WHEN nodo=9 THEN 1-bloqueo END) AS ok9,
           MAX(CASE WHEN nodo=10 THEN 1-bloqueo END) AS ok10
    FROM estado GROUP BY dia
    HAVING COUNT(*)=12 AND MIN(nodo)=1 AND MAX(nodo)=12
), detalle AS (
    SELECT zona_am, dia, bruto_cent-dto_cent AS neto,
           bruto_cent-dto_cent-unidades*unit_cent AS margen
    FROM lab_ventas_am
)
SELECT v.zona_am, SUM(v.neto) AS neto, SUM(v.margen) AS margen,
       SUM(CASE WHEN c.ok9=1 THEN v.neto ELSE 0 END) AS venta_ok,
       SUM(CASE WHEN c.ok10=1 THEN v.margen ELSE 0 END) AS publicable
FROM detalle v LEFT JOIN calendario c ON c.dia=v.dia
GROUP BY v.zona_am ORDER BY v.zona_am;
