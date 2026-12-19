WITH reservas AS (
    SELECT id_funcion,
           SUM(CASE WHEN estado='Asistio' THEN 1 ELSE 0 END) AS asistentes,
           SUM(CASE WHEN estado<>'Reembolsada' THEN 1 ELSE 0 END) AS vigentes,
           SUM(CASE WHEN estado<>'Reembolsada' THEN precio ELSE 0 END) AS ingreso
    FROM lab_reservas
    GROUP BY id_funcion
), sesiones AS (
    SELECT f.id_funcion,f.sede,f.fecha,f.turno,f.titulo,f.aforo,f.costo_fijo,
           COALESCE(r.asistentes,0) AS asistentes,
           COALESCE(r.vigentes,0) AS vigentes,
           COALESCE(r.ingreso,0) AS ingreso,
           COALESCE(r.ingreso,0)-f.costo_fijo-3*COALESCE(r.asistentes,0) AS contribucion
    FROM lab_funciones f
    LEFT JOIN reservas r ON f.id_funcion=r.id_funcion
    WHERE f.estado='Realizada'
), diario AS (
    -- Incluye las fechas del calendario de funciones aunque todas se hayan suspendido.
    SELECT d.fecha,COALESCE(SUM(s.contribucion),0) AS neto
    FROM (SELECT DISTINCT fecha FROM lab_funciones) d
    LEFT JOIN sesiones s ON d.fecha=s.fecha GROUP BY d.fecha
), ventanas AS (
    SELECT fecha,
        MIN(fecha) OVER(ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS inicio,
        COUNT(*) OVER(ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS dias,
        SUM(neto) OVER(ORDER BY fecha ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS total
    FROM diario
)
SELECT inicio,fecha AS cierre,total FROM ventanas WHERE dias=7
ORDER BY total DESC, fecha;
