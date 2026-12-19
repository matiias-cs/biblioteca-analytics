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
)
SELECT CONCAT(zona,'-',canal) AS clave, COUNT(*) AS tickets,SUM(importe) AS importe,SUM(aporte) AS aporte
FROM historico GROUP BY zona,canal ORDER BY zona,canal;
