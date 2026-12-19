WITH movimientos AS (
 SELECT g.id_giro,g.id_destino,g.dia_salida,g.enviadas,d.garantia,d.zona,g.dia_salida+d.plazo AS tope,
        r.id_retorno,r.dia_regreso,r.aptas,r.rotas,r.aptas+r.rotas AS unidades
 FROM lab_giros g JOIN lab_destinos d ON g.id_destino=d.id_destino
 LEFT JOIN lab_retornos r ON g.id_giro=r.id_giro
), por_giro AS (
 SELECT id_giro,id_destino,dia_salida,enviadas,garantia,zona,tope,
   COUNT(id_retorno) AS eventos,COALESCE(SUM(aptas),0) AS aptas,COALESCE(SUM(rotas),0) AS rotas,
   enviadas-COALESCE(SUM(unidades),0) AS pendientes,
   SUM(CASE WHEN dia_regreso<=tope THEN unidades ELSE 0 END) AS oportunas,
   MAX(dia_regreso) AS ultimo
 FROM movimientos GROUP BY id_giro,id_destino,dia_salida,enviadas,garantia,zona,tope
)
SELECT zona,SUM(enviadas*garantia) AS inicial,SUM(aptas*garantia) AS liberado,
 SUM(rotas*garantia) AS perdido,SUM(pendientes*garantia) AS retenido,
 SUM(CASE WHEN tope<=28 THEN pendientes*garantia ELSE 0 END) AS riesgo
FROM por_giro GROUP BY zona ORDER BY zona;
