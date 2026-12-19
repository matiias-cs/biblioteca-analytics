WITH eventos AS (
    SELECT id_ticket,dia_servicio,id_local,importe,costo,canal,0 AS secuencia,'I' AS op FROM lab_lavados
    UNION ALL
    SELECT DISTINCT id_ticket,dia_servicio,id_local,importe,costo,canal,secuencia,op
    FROM lab_cambios WHERE lote<=4
), orden AS (
    SELECT *,ROW_NUMBER() OVER (PARTITION BY id_ticket ORDER BY secuencia DESC) AS posicion
    FROM eventos
), finalizados AS (
    SELECT *,importe-costo AS aporte FROM orden WHERE posicion=1 AND op<>'D'
), historico AS (
    SELECT f.*,z.id_version,z.zona
    FROM finalizados f JOIN lab_zonas z ON z.id_local=f.id_local
      AND z.inicia<=f.dia_servicio AND f.dia_servicio<z.fin_excl
), puestos AS (
 SELECT zona,id_ticket,aporte,ROW_NUMBER() OVER (PARTITION BY zona ORDER BY aporte DESC,id_ticket) AS puesto
 FROM historico
)
SELECT CONCAT(zona,'-',puesto) AS clave,id_ticket,aporte
FROM puestos WHERE puesto<=3 ORDER BY zona,puesto;
