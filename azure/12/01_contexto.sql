-- Solo lectura. Conecta directamente a la base de práctica de Azure SQL Database.
-- Ejecuta aquí y en tu otra conexión si quieres contrastar sus identidades.
SELECT DB_NAME() AS base_actual, USER_NAME() AS usuario_base,
       ORIGINAL_LOGIN() AS login_inicial, IS_ROLEMEMBER('db_owner') AS miembro_owner;
SELECT v.objeto,v.accion,HAS_PERMS_BY_NAME(v.objeto,'OBJECT',v.accion) AS efectivo
FROM (VALUES ('dbo.entrada_sol12','INSERT'),('dbo.entrada_sol12','SELECT'),
             ('dbo.resumen_sol12','SELECT'),('dbo.publicar_sol12','EXECUTE')) v(objeto,accion);
-- 1 = permitido, 0 = no permitido. NULL requiere revisar el contexto,
-- la existencia o visibilidad del objeto y los argumentos de la función.
