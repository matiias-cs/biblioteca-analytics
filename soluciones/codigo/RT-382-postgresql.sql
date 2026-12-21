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
)
SELECT dia, SUM(falla) AS fallos, SUM(bloqueo) AS afectados,
       SUM(bloqueo - falla) AS heredados,
       SUM(CASE WHEN nodo BETWEEN 9 AND 12 THEN bloqueo ELSE 0 END) AS bloqueados
FROM estado GROUP BY dia ORDER BY dia;
