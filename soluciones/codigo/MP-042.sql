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
), destino AS (
 SELECT id_destino,zona,SUM(pendientes) AS cajas,SUM(pendientes*garantia) AS valor
 FROM por_giro WHERE tope<=28 GROUP BY id_destino,zona
), pares AS (
 SELECT CONCAT(a.id_destino,'-',b.id_destino) AS par,a.cajas+b.cajas AS cajas,a.valor+b.valor AS valor
 FROM destino a JOIN destino b ON a.id_destino<b.id_destino AND a.zona<>b.zona
)
SELECT par,cajas,valor FROM pares p
-- Para obtener solo la frontera, activa las tres lineas siguientes.
-- WHERE NOT EXISTS (SELECT 1 FROM pares q
-- WHERE q.cajas>=p.cajas AND q.valor>=p.valor
-- AND (q.cajas>p.cajas OR q.valor>p.valor))
ORDER BY valor DESC;
