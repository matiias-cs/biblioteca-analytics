WITH base AS (
 SELECT p.*,r.precio,r.costo,p.solicitados-p.vendidos AS faltan,
    (r.precio-r.costo)*p.vendidos-r.costo*p.merma AS aporte
 FROM lab_pedidos_flor p JOIN lab_ramos r ON p.flor=r.flor
), grupos AS (
 SELECT flor,dia,faltan,dia-ROW_NUMBER() OVER(PARTITION BY flor ORDER BY dia) AS grupo
 FROM base WHERE faltan>0
), rachas AS (
 SELECT flor,grupo,MIN(dia) AS inicio,MAX(dia) AS fin,COUNT(*) AS largo,SUM(faltan) AS faltan
 FROM grupos GROUP BY flor,grupo
)
SELECT flor,COUNT(*) AS rachas,MAX(largo) AS maximo,SUM(faltan) AS faltan
FROM rachas GROUP BY flor ORDER BY flor;
