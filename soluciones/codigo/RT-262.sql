-- PostgreSQL y SQL Server. Requiere el grupo 12.
SELECT perfil,SUM(requerido) AS requerido,SUM(efectivo) AS efectivo,
 SUM(CASE WHEN requerido=1 AND efectivo=0 THEN 1 ELSE 0 END) AS faltan,
 SUM(CASE WHEN requerido=0 AND efectivo=1 THEN 1 ELSE 0 END) AS sobran
FROM lab_accesos_sol GROUP BY perfil ORDER BY perfil;
