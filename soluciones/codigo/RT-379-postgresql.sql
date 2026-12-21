-- Para la red validada de 12 nodos. El límite evita trayectorias no acotadas.
WITH RECURSIVE caminos(origen, actual, saltos) AS (
    SELECT nodo, nodo, 0 FROM lab_activos_am
    UNION ALL
    SELECT c.origen, a.hijo_am, c.saltos + 1
    FROM caminos c JOIN lab_arcos_am a ON c.actual = a.padre_am
    WHERE c.saltos < 11
), destinos AS (
    SELECT DISTINCT origen, actual FROM caminos
)
SELECT d.origen AS nodo,
       SUM(CASE WHEN d.actual <> d.origen THEN 1 ELSE 0 END) AS descendientes,
       SUM(CASE WHEN a.capa = 'BI' THEN 1 ELSE 0 END) AS paneles
FROM destinos d JOIN lab_activos_am a ON a.nodo = d.actual
GROUP BY d.origen ORDER BY d.origen;
