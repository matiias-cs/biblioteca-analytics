-- PostgreSQL o SQL Server. Usa primero la carga 18 de tu motor.
WITH compras AS (
    SELECT persona,SUM(bruto_cent-canje_cent-costo_cent) AS margen
    FROM lab_pedidos_tr GROUP BY persona
), aportes AS (
    SELECT p.persona,CONCAT(p.canal_tr,p.brazo) AS grupo,COALESCE(o.margen,0) AS margen,
           CASE WHEN p.brazo='Cupon' THEN c.contacto_cent ELSE 0 END AS contacto
    FROM lab_personas_tr p JOIN lab_canales_tr c ON c.canal_tr=p.canal_tr
    LEFT JOIN compras o ON o.persona=p.persona
)
SELECT grupo,COUNT(*) AS asignados,SUM(margen) AS margen,SUM(contacto) AS contacto,
       SUM(margen-contacto) AS aporte
FROM aportes GROUP BY grupo ORDER BY grupo;
-- El cargo equivocado se puede reproducir por separado:
-- SELECT SUM(c.contacto_cent) FROM lab_pedidos_tr o
-- JOIN lab_personas_tr p ON o.persona=p.persona JOIN lab_canales_tr c ON c.canal_tr=p.canal_tr
-- WHERE p.brazo='Cupon';
