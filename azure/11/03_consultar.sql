-- Antes de aprobar la primera versión el resultado no tiene filas.
-- Ningún lector debe sumar distintas ejecuciones.
SELECT e.semana, COUNT(*) AS filas, SUM(e.aptas) AS aptas,
       SUM(e.rotas) AS rotas, SUM(e.aptas+e.rotas) AS unidades
FROM dbo.az11_etapa AS e
JOIN dbo.az11_actual AS a ON a.corrida=e.corrida AND a.unico=1
GROUP BY e.semana
ORDER BY e.semana;
