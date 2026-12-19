WITH presencia AS (
    SELECT id_cesta,id_libro FROM lab_detalle
    GROUP BY id_cesta,id_libro HAVING SUM(unidades-devueltas)>0
), pares AS (
    SELECT a.id_libro AS a,b.id_libro AS b, COUNT(*) AS juntas
    FROM presencia a JOIN presencia b ON a.id_cesta=b.id_cesta AND a.id_libro<b.id_libro
    GROUP BY a.id_libro,b.id_libro
)
SELECT a*100+b AS par, juntas
FROM pares WHERE juntas>=100 ORDER BY juntas DESC,a,b;
