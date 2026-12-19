# Entrega 08 · ¿Qué harías con el último motor?

**50 prácticas nuevas** · 24 retos técnicos · 7 ejercicios de razonamiento · 11 casos de estudio · 4 miniproyectos · 2 entrevistas · 2 simulaciones

[Cómo conservar tu avance](EMPIEZA.md) · [Medir rendimiento](RENDIMIENTO.md) · [Casos y rúbrica](CASOS.md) · [Datos](../datos/README.md)

**Brinco** fabrica robots para escuelas. Dos pedidos compiten por las mismas piezas. Antes de prometer una entrega, sigue cada componente y comprueba qué pasa si cambian los costos o se agota un material. Prueba [RT-161](../practicas/RT-161.md) · [RT-164](../practicas/RT-164.md) · [RT-174](../practicas/RT-174.md).

**Prisma** recibe valoraciones al salir del museo. Hay visitas sin respuesta, notas corregidas y opiniones retiradas. El resultado general y los indicadores por modalidad cuentan historias distintas. Investiga con [RT-160](../practicas/RT-160.md) · [RA-052](../practicas/RA-052.md) · [MP-028](../practicas/MP-028.md).

## Si tienes una hora

| Área | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| SQL | Reconstruye la encuesta y corrige un titular | [RT-160](../practicas/RT-160.md) · 40 min | [RA-049](../practicas/RA-049.md) · 20 min |
| Excel | Calcula costos y concilia los sobrantes | [RT-161](../practicas/RT-161.md) · 40 min | [RA-051](../practicas/RA-051.md) · 20 min |
| Python | Compara las versiones y explica la caída | [RT-166](../practicas/RT-166.md) · 40 min | [EN-015](../practicas/EN-015.md) · 20 min |
| Power BI | Mide la cobertura y revisa el formulario | [RT-163](../practicas/RT-163.md) · 40 min | [RA-054](../practicas/RA-054.md) · 20 min |
| Criterio analítico | Explica el cambio y decide sobre un bono | [RA-052](../practicas/RA-052.md) · 25 min | [CN-071](../practicas/CN-071.md) · 35 min |

Para volver a practicar, abre `INICIO.html` y pulsa **Guardar para repasar** en una ficha. La encontrarás en **Mi progreso** y en el filtro de estado **Para repasar**. La marca se guarda en el respaldo de progreso aunque ya hayas terminado la actividad.

En las seis soluciones de pandas de esta entrega puedes guardar la salida como CSV. Por ejemplo, desde la carpeta de la biblioteca, usa `python soluciones/codigo/RT-166.py > resultado_166.csv` en el símbolo del sistema de Windows o una terminal de Linux. Los mensajes de diagnóstico van por separado. Usa un nombre libre para evitar sobrescribir tu trabajo.

## Tres decisiones con datos públicos

| Caso | Tiempo | Decisión |
|---|---:|---|
| [CN-065](../practicas/CN-065.md) · Machupicchu | 35 min | ¿Se recuperó el volumen de visitas de 2019? |
| [CN-066](../practicas/CN-066.md) · LEGO | 40 min | ¿Cómo puede aumentar el resultado mientras cae el margen? |
| [CN-067](../practicas/CN-067.md) · Apple | 50 min | ¿Cuánto del cambio de margen explica la mezcla de ventas? |

Los datos son históricos. Los encargos se diseñaron para practicar. Cada caso incluye su CSV y un enlace a la fuente original.

## Elige tu ruta

| Área | Orden sugerido |
|---|---|
| SQL y rendimiento | [RT-160](../practicas/RT-160.md) · [RT-164](../practicas/RT-164.md) · [RT-168](../practicas/RT-168.md) · [RT-172](../practicas/RT-172.md) · [RT-176](../practicas/RT-176.md) · [RT-179](../practicas/RT-179.md) |
| Excel y Power Query | [RT-161](../practicas/RT-161.md) · [RT-165](../practicas/RT-165.md) · [RT-169](../practicas/RT-169.md) · [RT-173](../practicas/RT-173.md) · [RT-177](../practicas/RT-177.md) · [MP-030](../practicas/MP-030.md) |
| Power BI y DAX | [RT-163](../practicas/RT-163.md) · [RT-167](../practicas/RT-167.md) · [RT-171](../practicas/RT-171.md) · [RT-175](../practicas/RT-175.md) · [RT-183](../practicas/RT-183.md) · [MP-028](../practicas/MP-028.md) |
| Python y optimización | [RT-162](../practicas/RT-162.md) · [RT-166](../practicas/RT-166.md) · [RT-170](../practicas/RT-170.md) · [RT-174](../practicas/RT-174.md) · [RT-178](../practicas/RT-178.md) · [MP-029](../practicas/MP-029.md) |
| Azure SQL, PySpark y Parquet | [RT-180](../practicas/RT-180.md) · [RT-181](../practicas/RT-181.md) · [RT-182](../practicas/RT-182.md) · [MP-031](../practicas/MP-031.md) |
| Informes públicos | [CN-065](../practicas/CN-065.md) · [CN-066](../practicas/CN-066.md) · [CN-067](../practicas/CN-067.md) |
| Encuestas y comunicación | [RA-049](../practicas/RA-049.md) · [RA-050](../practicas/RA-050.md) · [RA-052](../practicas/RA-052.md) · [RA-054](../practicas/RA-054.md) · [CN-069](../practicas/CN-069.md) · [CN-071](../practicas/CN-071.md) · [CN-073](../practicas/CN-073.md) · [CN-075](../practicas/CN-075.md) · [EN-015](../practicas/EN-015.md) · [SE-015](../practicas/SE-015.md) |
| Producción y compras | [RA-048](../practicas/RA-048.md) · [RA-051](../practicas/RA-051.md) · [RA-053](../practicas/RA-053.md) · [CN-068](../practicas/CN-068.md) · [CN-070](../practicas/CN-070.md) · [CN-072](../practicas/CN-072.md) · [CN-074](../practicas/CN-074.md) · [EN-016](../practicas/EN-016.md) · [SE-014](../practicas/SE-014.md) |

## Preparación

Los cinco CSV simulados suman **9 181 filas**. Puedes usar este grupo por separado. Si cargaste las entregas anteriores, solo añade el grupo 08 en tu motor de práctica.

- **Brinco** · [articulos.csv](../datos/csv_08/articulos.csv) · [montaje.csv](../datos/csv_08/montaje.csv) · [encargos.csv](../datos/csv_08/encargos.csv)
- **Prisma** · [visitas.csv](../datos/csv_08/visitas.csv) · [opiniones.csv](../datos/csv_08/opiniones.csv)
- **Grupo 08** · [PostgreSQL](../datos/carga_08_postgresql.sql) · [SQL Server](../datos/carga_08_sqlserver.sql)

Para RT-164, RT-168 y RT-179 la solución incluye una consulta recursiva por motor. RT-180 se puede practicar en SQL Server local. RT-181, RT-182 y MP-031 funcionan en Spark local. Sus variantes en SQL o pandas sirven para revisar la lógica antes de estudiar Spark.

## Comprueba tus tablas

Usa **Entrega 08** y el filtro **Comprobar CSV**. Estas 29 prácticas permiten contrastar una tabla completa antes de abrir la solución.

[RT-160](../practicas/RT-160.md) · [RT-161](../practicas/RT-161.md) · [RT-162](../practicas/RT-162.md) · [CN-068](../practicas/CN-068.md) · [RT-163](../practicas/RT-163.md) · [RT-164](../practicas/RT-164.md) · [CN-069](../practicas/CN-069.md) · [RT-165](../practicas/RT-165.md) · [RT-166](../practicas/RT-166.md) · [CN-070](../practicas/CN-070.md) · [RT-168](../practicas/RT-168.md) · [RT-169](../practicas/RT-169.md) · [MP-028](../practicas/MP-028.md) · [RT-170](../practicas/RT-170.md) · [RT-172](../practicas/RT-172.md) · [RT-173](../practicas/RT-173.md) · [RT-174](../practicas/RT-174.md) · [RT-175](../practicas/RT-175.md) · [MP-029](../practicas/MP-029.md) · [RT-176](../practicas/RT-176.md) · [RT-177](../practicas/RT-177.md) · [RT-178](../practicas/RT-178.md) · [MP-030](../practicas/MP-030.md) · [RT-179](../practicas/RT-179.md) · [RT-180](../practicas/RT-180.md) · [RT-181](../practicas/RT-181.md) · [RT-182](../practicas/RT-182.md) · [RT-183](../practicas/RT-183.md) · [MP-031](../practicas/MP-031.md)

## Las 50 fichas en orden sugerido

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-160 · La opinión que se borró a última hora](../practicas/RT-160.md) | SQL Server o PostgreSQL | Guiada | 40 min |
| [RA-048 · ¿Cuántas veces puede gastarse una rueda?](../practicas/RA-048.md) | Razonamiento | Guiada | 15 min |
| [CN-065 · ¿Volvimos al nivel de 2019?](../practicas/CN-065.md) | Herramienta libre | Independiente | 35 min |
| [RT-161 · Las piezas escondidas del Lince](../practicas/RT-161.md) | Excel | Semiguiada | 40 min |
| [RT-162 · El robot que se necesitaba a sí mismo](../practicas/RT-162.md) | Python | Independiente | 55 min |
| [CN-068 · El anticipo llega con retraso](../practicas/CN-068.md) | Herramienta libre | Independiente | 45 min |
| [RT-163 · Dos tarjetas para una sola encuesta](../practicas/RT-163.md) | Power BI | Guiada | 40 min |
| [RA-049 · ¿Estamos midiendo visitas o visitantes?](../practicas/RA-049.md) | Razonamiento | Exploratoria | 20 min |
| [RT-164 · De un kit a su último tornillo](../practicas/RT-164.md) | SQL Server o PostgreSQL | Semiguiada | 55 min |
| [CN-069 · Una sola sala para el nuevo cartel](../practicas/CN-069.md) | Herramienta libre | Exploratoria | 40 min |
| [RT-165 · La compra que solo se vende por cajas](../practicas/RT-165.md) | Excel | Semiguiada | 50 min |
| [CN-066 · Más resultado por año, menos por corona](../practicas/CN-066.md) | Herramienta libre | Semiguiada | 40 min |
| [RT-166 · Cambiar de opinión también cuenta](../practicas/RT-166.md) | Python | Independiente | 40 min |
| [RA-050 · El tamaño de una mejora](../practicas/RA-050.md) | Razonamiento | Semiguiada | 20 min |
| [RT-167 · Una línea roja antes del día ocho](../practicas/RT-167.md) | Power BI | Independiente | 55 min |
| [CN-070 · La orden que incluyó las anulaciones](../practicas/CN-070.md) | Herramienta libre | Semiguiada | 40 min |
| [RT-168 · El calendario de faltantes](../practicas/RT-168.md) | SQL Server o PostgreSQL | Independiente | 60 min |
| [RA-051 · La caja cerrada y el costo consumido](../practicas/RA-051.md) | Razonamiento | Semiguiada | 20 min |
| [RT-169 · La mezcla de visitantes mueve la aguja](../practicas/RT-169.md) | Excel | Semiguiada | 45 min |
| [MP-028 · Un museo, dos historias en la misma pantalla](../practicas/MP-028.md) | SQL y Power BI | Independiente | 3–4 h |
| [RT-170 · La fila que se detuvo en el encargo 59](../practicas/RT-170.md) | Python | Independiente | 50 min |
| [CN-067 · ¿Cuánto explica la mezcla de Servicios?](../practicas/CN-067.md) | Herramienta libre | Exploratoria | 50 min |
| [RT-171 · Un indicador que puede decir «sin base»](../practicas/RT-171.md) | Power BI | Independiente | 50 min |
| [RA-052 · La comparación al revés](../practicas/RA-052.md) | Razonamiento | Independiente | 25 min |
| [RT-172 · Los minutos que se repiten](../practicas/RT-172.md) | SQL Server o PostgreSQL | Semiguiada | 35 min |
| [CN-071 · ¿Se ganó el bono de atención?](../practicas/CN-071.md) | Herramienta libre | Independiente | 35 min |
| [RT-173 · Un motor más caro y tres presupuestos](../practicas/RT-173.md) | Excel | Exploratoria | 40 min |
| [EN-015 · Explícale la caída a alguien que no usa Excel](../practicas/EN-015.md) | Razonamiento | Independiente | 20 min |
| [RT-174 · El plan que deja un cable libre](../practicas/RT-174.md) | Python | Exploratoria | 65 min |
| [CN-072 · Buscando S/ 893 en el almacén](../practicas/CN-072.md) | Herramienta libre | Exploratoria | 40 min |
| [RT-175 · La matriz de ventas que multiplicaba robots](../practicas/RT-175.md) | Power BI | Independiente | 45 min |
| [MP-029 · Una revisión del diseño a mitad del pedido](../practicas/MP-029.md) | Python | Independiente | 2–3 h |
| [RT-176 · Una tendencia que cruza el cambio de etapa](../practicas/RT-176.md) | SQL Server o PostgreSQL | Semiguiada | 45 min |
| [RA-053 · Diez minutos que nadie midió](../practicas/RA-053.md) | Razonamiento | Exploratoria | 15 min |
| [RT-177 · El control que debe sobrevivir a una actualización](../practicas/RT-177.md) | Excel | Independiente | 45 min |
| [CN-073 · La meta del 75 % tiene dos precios](../practicas/CN-073.md) | Herramienta libre | Semiguiada | 40 min |
| [RT-178 · La opinión de quienes guardaron silencio](../practicas/RT-178.md) | Python | Exploratoria | 40 min |
| [MP-030 · Tres escuelas y una última vacante](../practicas/MP-030.md) | Excel | Exploratoria | 2–3 h |
| [RA-054 · La tasa que permanece inmóvil](../practicas/RA-054.md) | Razonamiento | Independiente | 20 min |
| [CN-074 · Un descuento para el club de robótica](../practicas/CN-074.md) | Herramienta libre | Independiente | 45 min |
| [RT-179 · ¿Hace falta expandir cada encargo?](../practicas/RT-179.md) | SQL Server o PostgreSQL | Independiente | 55 min |
| [RT-180 · Una consulta para el cierre del día](../practicas/RT-180.md) | Azure SQL Database o SQL Server | Semiguiada | 45 min |
| [EN-016 · ¿Por qué no basta con DISTINCT?](../practicas/EN-016.md) | Razonamiento | Semiguiada | 20 min |
| [CN-075 · Una pantalla nueva en la recepción](../practicas/CN-075.md) | Herramienta libre | Exploratoria | 45 min |
| [RT-181 · Un voto por visita en Spark](../practicas/RT-181.md) | PySpark | Guiada | 45 min |
| [SE-014 · Cambio de presupuesto en plena feria](../practicas/SE-014.md) | Herramienta libre | Independiente | 60 min |
| [RT-182 · Las salas envían su propio resumen](../practicas/RT-182.md) | PySpark | Semiguiada | 50 min |
| [RT-183 · ¿Qué significa una visita excelente?](../practicas/RT-183.md) | Power BI | Exploratoria | 40 min |
| [MP-031 · ¿Vale la pena partir un archivo pequeño?](../practicas/MP-031.md) | PySpark y Parquet | Semiguiada | 2–3 h |
| [SE-015 · Faltan sesenta minutos para la rueda de prensa](../practicas/SE-015.md) | Herramienta libre | Independiente | 60 min |


[Entrega 07](ENTREGA_07.md) · [Índice general](../README.md)
