-- Ejecuta solo en una base de práctica con el grupo 14 en el esquema dbo.
-- Esta instrucción crea una vista nueva. No reemplaza objetos existentes.
CREATE VIEW dbo.lab_v_entradas_bu AS
SELECT m.id_mov, f.id_funcion,
       DATEADD(day, f.dia - 1, CAST('20260101' AS datetime2)) AS fecha_funcion,
       DATEADD(day, m.dia_carga - 1, CAST('20260101' AS datetime2)) AS fecha_carga,
       m.canal, m.entradas, m.importe_cent
FROM dbo.lab_mov_bu AS m
JOIN dbo.lab_funciones_bu AS f ON f.id_funcion = m.id_funcion;
