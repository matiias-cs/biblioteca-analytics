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
)
SELECT sede,turno,COUNT(*) AS funciones,SUM(aforo) AS asientos,SUM(asistentes) AS asistentes,
       SUM(ingreso) AS ingreso, SUM(contribucion) AS contribucion,
       SUM(CASE WHEN contribucion<0 THEN 1 ELSE 0 END) AS negativas
FROM sesiones GROUP BY sede,turno ORDER BY sede,turno;
