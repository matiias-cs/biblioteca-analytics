WITH orden AS (
    SELECT operador,real_min-promesa_min AS desvio,
        ROW_NUMBER() OVER(PARTITION BY operador ORDER BY real_min-promesa_min,id_envio) AS posicion,
        COUNT(*) OVER(PARTITION BY operador) AS n
    FROM lab_envios WHERE estado='Entregado'
)
SELECT operador, n, posicion, desvio AS p90
FROM orden WHERE posicion=CEILING(0.9*n)
ORDER BY operador;
