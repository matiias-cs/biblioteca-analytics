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
)
SELECT f.id_ticket,COUNT(z.id_version) AS coincidencias
FROM finalizados f LEFT JOIN lab_zonas z ON z.id_local=f.id_local
 AND z.inicia<=f.dia_servicio AND f.dia_servicio<z.fin_excl
GROUP BY f.id_ticket HAVING COUNT(z.id_version)<>1;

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
SELECT zona,COUNT(*) AS tickets,SUM(importe) AS importe,SUM(aporte) AS aporte
FROM historico GROUP BY zona ORDER BY zona;
