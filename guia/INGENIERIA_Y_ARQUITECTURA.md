# Fundamentos de ingeniería y arquitectura de datos

**Ruta para analistas · 134 actividades · Nivel básico a intermedio en arquitectura**

El objetivo es que puedas seguir una cifra desde el origen hasta un informe, encontrar dónde se alteró y corregirla sin perder el historial. Algunas tareas usan SQL, Python, Power BI o Excel a nivel avanzado. Puedes practicar el diseño en local sin contratar servicios.

La **ingeniería de datos** se ocupa aquí de recibir, validar, transformar y actualizar datos. La **arquitectura de datos** define dónde se guardan, cómo se relacionan y qué versión consulta cada usuario. La [formación analítica](CASOS.md) tiene su propio espacio para formular preguntas, contrastar explicaciones y recomendar decisiones.

## ¿Qué pasa si un proceso se interrumpe?

**Entrega 19 · 12 actividades.** Empieza por el [laboratorio de Dársena](../azure/19/README.md). Distingue la copia original en el lago, el detalle validado y la publicación en el almacén. Prueba qué ocurre al repetir una página. En Cobalto controla la cobertura de cada mes y en Bambú comprueba el resumen en Parquet. El objetivo es reconocer con qué datos puede trabajar un analista cuando una carga falla.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-437 · La tercera página se cayó a mitad de carga](../practicas/RT-437.md) | Azure Data Factory y Azure SQL | Semiguiada | 45 min |
| [RT-438 · Cuatro socios desaparecen de la lista](../practicas/RT-438.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-440 · El cursor vuelve a entregar una página](../practicas/RT-440.md) | Python · API REST | Semiguiada | 60 min |
| [RT-445 · El cero que inventó una baja](../practicas/RT-445.md) | Excel · Power Query | Semiguiada | 45 min |
| [RT-441 · Dos procesos reclaman el mismo lote](../practicas/RT-441.md) | Azure SQL Database o PostgreSQL | Exploratoria | 60 min |
| [RT-458 · Un contrato para publicar meses completos](../practicas/RT-458.md) | Azure Data Factory y Azure SQL | Exploratoria | 50 min |
| [RT-459 · El extracto que revela demasiado](../practicas/RT-459.md) | Azure SQL Database o PostgreSQL | Exploratoria | 55 min |
| [RT-455 · Del CSV al resumen semanal en Spark](../practicas/RT-455.md) | PySpark · Parquet | Semiguiada | 60 min |
| [RT-456 · Cuando el tablero deja de emitir alertas](../practicas/RT-456.md) | Azure Data Factory y Azure SQL | Independiente | 45 min |
| [MP-084 · Del extracto bancario a una carga recuperable](../practicas/MP-084.md) | Python y Azure Data Factory | Independiente | 3–4 h |
| [MP-088 · El almacén de altas, bajas y regresos](../practicas/MP-088.md) | Azure SQL Database o PostgreSQL | Independiente | 3–4 h |
| [EN-045 · ¿En qué tabla guardarías el alquiler?](../practicas/EN-045.md) | Defensa oral | Independiente | 15 min |

## ¿Qué sabía el equipo cuando cerró la semana?

**Entrega 18 · 12 actividades sobre inventarios y cierres.** En el [laboratorio de Ronda](../azure/18/README.md) llegan entregas parciales y semanas repetidas. Compara lo que se sabe hoy con lo que se podía publicar el viernes.

| Objetivo | Fichas |
|---|---|
| Distinguir un viaje, una entrega y un saldo | [RT-403](../practicas/RT-403.md) · [RT-404](../practicas/RT-404.md) · [RT-405](../practicas/RT-405.md) |
| Preparar particiones y repetir una carga | [RT-406](../practicas/RT-406.md) · [RT-407](../practicas/RT-407.md) · [MP-077](../practicas/MP-077.md) |
| Evaluar un plan de Spark y poner a prueba las claves | [RT-408](../practicas/RT-408.md) · [RT-409](../practicas/RT-409.md) |
| Conciliar existencias y diseñar el almacén | [RT-410](../practicas/RT-410.md) · [MP-078](../practicas/MP-078.md) |
| Defender el cierre ante el equipo | [EN-038](../practicas/EN-038.md) · [SE-028](../practicas/SE-028.md) |

## ¿Qué informes puedo publicar?

**Entrega 17 · 12 actividades de linaje y recuperación.** Practica con el [laboratorio de Ámbar](../azure/17/README.md). Empieza con los controles del día 2 e intenta anticipar qué conservarías si una rama necesita repetirse.

| Objetivo | Fichas |
|---|---|
| Rastrear dependencias y detectar ciclos | [RT-378](../practicas/RT-378.md) · [RT-379](../practicas/RT-379.md) · [RT-380](../practicas/RT-380.md) |
| Organizar tareas y recuperar datos | [RT-381](../practicas/RT-381.md) · [RT-382](../practicas/RT-382.md) · [RT-383](../practicas/RT-383.md) · [MP-071](../practicas/MP-071.md) |
| Comparar el cálculo y la publicación | [RT-384](../practicas/RT-384.md) · [RT-385](../practicas/RT-385.md) · [MP-072](../practicas/MP-072.md) |
| Comunicar y recuperar un incidente | [EN-035](../practicas/EN-035.md) · [SE-027](../practicas/SE-027.md) |

## Del endpoint al cierre semanal

**Entrega 16 · 12 prácticas de integración y modelado.** En el [laboratorio de Repara](../laboratorio/16/README.md) los mensajes, órdenes y movimientos de caja tienen claves diferentes. Puedes ejecutar el servicio y cargar en SQLite localmente. Azure es opcional.

| Objetivo | Fichas |
|---|---|
| Leer una API y validar cobertura | [RT-353](../practicas/RT-353.md) · [RT-354](../practicas/RT-354.md) · [RT-355](../practicas/RT-355.md) · [RT-356](../practicas/RT-356.md) |
| Resolver versiones y escribir transacciones | [RT-357](../practicas/RT-357.md) · [RT-358](../practicas/RT-358.md) · [MP-065](../practicas/MP-065.md) |
| Integrar archivos y modelar vigencias | [RT-359](../practicas/RT-359.md) · [RT-360](../practicas/RT-360.md) · [MP-066](../practicas/MP-066.md) |
| Explicar reintentos y recuperar un cierre | [EN-033](../practicas/EN-033.md) · [SE-026](../practicas/SE-026.md) |

## Recibir datos anidados y preparar la liquidación

**Entrega 15 · 12 prácticas de Azure.** En el [laboratorio de Racimo](../azure/15/README.md) cada archivo trae una lista de bandejas dentro de cada envío. Puedes practicar el flujo en local y explorar la variante en Azure.

| Objetivo | Fichas |
|---|---|
| Conservar cabeceras y detalle | [RT-328](../practicas/RT-328.md) · [RT-329](../practicas/RT-329.md) · [MP-059](../practicas/MP-059.md) |
| Validar claves y calidad con Azure SQL | [RT-330](../practicas/RT-330.md) · [RT-332](../practicas/RT-332.md) · [MP-060](../practicas/MP-060.md) |
| Controlar reenvíos y conocer Delta Lake | [RT-331](../practicas/RT-331.md) · [RT-333](../practicas/RT-333.md) · [EN-031](../practicas/EN-031.md) |
| Elegir particiones y comprobar el cierre | [RT-334](../practicas/RT-334.md) · [RT-335](../practicas/RT-335.md) · [SE-025](../practicas/SE-025.md) |

## Del origen al informe de Power BI

**Entrega 14 · 12 prácticas de Azure.** En el [laboratorio de Butaca](../azure/14/README.md) hay cinco carpetas de carga y cuatro semanas de funciones. Sigue el camino de una cifra hasta el tablero. Puedes trabajar con archivos locales y simular el cierre antes de conectarte a una base de prueba.

| Objetivo | Fichas |
|---|---|
| Entender una conexión y sus límites | [RT-304](../practicas/RT-304.md) · [EN-029](../practicas/EN-029.md) |
| Comparar cortes, ventanas y fronteras | [RT-305](../practicas/RT-305.md) · [RT-306](../practicas/RT-306.md) · [RT-308](../practicas/RT-308.md) |
| Medir el rendimiento del modelo y del origen | [RT-307](../practicas/RT-307.md) · [RT-309](../practicas/RT-309.md) · [MP-053](../practicas/MP-053.md) |
| Revisar el grano y localizar fechas afectadas | [RT-310](../practicas/RT-310.md) · [RT-311](../practicas/RT-311.md) · [MP-054](../practicas/MP-054.md) |
| Diagnosticar un cierre equivocado | [SE-024](../practicas/SE-024.md) |

## Tres fuentes para un solo cierre

**Entrega 13 · 12 prácticas de Azure.** El [laboratorio de Muelle](../azure/13/README.md) incluye tres lotes físicos para ensayar una publicación diaria y una bitácora con 28 días de historia. Empieza en local. Puedes recrear el flujo en Azure si cuentas con un entorno de práctica.

| Objetivo | Fichas |
|---|---|
| Distinguir archivo presente, intento y aceptación | [RT-280](../practicas/RT-280.md) · [RT-281](../practicas/RT-281.md) · [EN-026](../practicas/EN-026.md) |
| Medir esperas y priorizar mejoras | [RT-282](../practicas/RT-282.md) · [RT-283](../practicas/RT-283.md) · [RT-286](../practicas/RT-286.md) |
| Repetir intentos y proteger el cierre | [RT-284](../practicas/RT-284.md) · [RT-287](../practicas/RT-287.md) · [SE-023](../practicas/SE-023.md) |
| Preparar la capa de consulta y el modelo dimensional | [RT-285](../practicas/RT-285.md) · [MP-049](../practicas/MP-049.md) |
| Integrar el flujo y defender las pruebas | [MP-048](../practicas/MP-048.md) |

## Del archivo corregido a una publicación recuperable

**Entrega 12 · 12 prácticas de Azure.** En el [laboratorio de Solana](../azure/12/README.md) vas a distinguir la fecha de negocio de la llegada del dato, confirmar un lote una sola vez y comprobar qué información puede leer cada perfil. El simulador funciona sin cuenta. En la opción en la nube usa un entorno de ensayo y revisa el costo de cada servicio.

| Objetivo | Fichas |
|---|---|
| Revisar identidad, conexión y permisos efectivos | [RT-256](../practicas/RT-256.md) · [RT-262](../practicas/RT-262.md) · [EN-023](../practicas/EN-023.md) |
| Organizar la entrada y valorar la retención | [RT-257](../practicas/RT-257.md) · [RT-263](../practicas/RT-263.md) |
| Probar una carga incremental y sus controles | [RT-258](../practicas/RT-258.md) · [RT-260](../practicas/RT-260.md) |
| Construir una vista y reconocer periodos corregidos | [RT-259](../practicas/RT-259.md) · [RT-261](../practicas/RT-261.md) · [RT-264](../practicas/RT-264.md) |
| Recuperar la publicación tras una interrupción | [MP-044](../practicas/MP-044.md) · [SE-022](../practicas/SE-022.md) |

## Del lago a un informe de garantías

**Entrega 11 · 12 actividades de Azure para analistas.** Usa el [laboratorio de Azure](../azure/11/README.md) para elegir nivel y trabajar con cuatro particiones semanales. La simulación local funciona con Python sin instalar dependencias. La configuración real requiere un entorno autorizado y puede generar costos.

| Qué quieres conseguir | Evidencia | Fichas |
|---|---|---|
| Leer una partición y su catálogo | Rutas, claves, conteos y una lista de archivos. | [RT-232](../practicas/RT-232.md) · [RT-233](../practicas/RT-233.md) |
| Entender la copia | Mapeo a una tabla, diagnóstico de errores y explicación oral. | [RT-234](../practicas/RT-234.md) · [RT-235](../practicas/RT-235.md) · [EN-021](../practicas/EN-021.md) |
| Comprobar un reintento | Dos versiones y una verificación de contenido por clave. | [RT-236](../practicas/RT-236.md) · [RT-237](../practicas/RT-237.md) |
| Preparar el informe | Consulta por rango y control de totales para Power BI. | [RT-238](../practicas/RT-238.md) · [RT-239](../practicas/RT-239.md) |
| Coordinar el proceso | Prueba de concurrencia, flujo completo e incidente de publicación. | [RT-240](../practicas/RT-240.md) · [MP-040](../practicas/MP-040.md) · [SE-020](../practicas/SE-020.md) |

Puedes empezar por el nivel intermedio si ya sabes explicar cómo se conectan una carpeta, un conjunto de datos y una tabla. La señal de avance es poder detectar una copia incompleta, defender el resultado de una segunda carga y decir qué se mantiene visible tras un fallo.

## Cuando cambia el archivo de origen

**Entrega 10 · 12 actividades nuevas en esta ruta.** Pórtico cambió el sistema de reservas a mitad del mes. La hora y el precio ya no se expresan en las mismas unidades. La tarea del analista es demostrar que la métrica sobrevive al cambio. Puedes trabajar con los CSV locales del grupo 10.

| Pregunta práctica | Evidencia que vas a producir | Fichas |
|---|---|---|
| ¿Cómo recibo dos versiones? | Un mapa de columnas y unidades y una preparación reutilizable con Power Query. | [RT-208](../practicas/RT-208.md) · [RT-210](../practicas/RT-210.md) |
| ¿Qué se conserva si una fila falla dos veces? | Una fila por reserva rechazada y un desglose independiente de sus motivos. | [RT-209](../practicas/RT-209.md) |
| ¿Cómo detecto una entrega incompleta? | Una comparación por día con el manifiesto y una prueba de sustitución de claves. | [RT-211](../practicas/RT-211.md) · [RT-216](../practicas/RT-216.md) |
| ¿Quién necesita ver los importes? | Dos vistas con distinto nivel de detalle y una justificación de acceso. | [RT-212](../practicas/RT-212.md) |
| ¿Cuándo puedo actualizar? | Un flujo de aceptación diaria con reintentos y una prueba de compatibilidad. | [RT-213](../practicas/RT-213.md) · [RT-214](../practicas/RT-214.md) |
| ¿Y si cambia el orden de las columnas? | Un ejemplo con PySpark o SQL que detecta el cambio aun con tipos compatibles. | [RT-215](../practicas/RT-215.md) |
| ¿Qué haría en mi primer día de trabajo? | Un informe recuperable, una defensa oral y un incidente en tres rondas. | [MP-036](../practicas/MP-036.md) · [EN-019](../practicas/EN-019.md) · [SE-018](../practicas/SE-018.md) |

**Una hora para empezar.** Usa 40 minutos en RT-208 y 20 en EN-019. Termina con una prueba que detecte una tarifa en la unidad equivocada incluso si el proveedor también se equivocó al generar su total de control.

**Si llegas hasta el miniproyecto**, guarda una captura del resultado antes y después de un fallo. Añade una frase que explique qué quedó pendiente y quién puede volver a publicar. El diseño en Azure es opcional y el ejercicio de acceso se resuelve con vistas o consultas de práctica.

## Fundamentos de la entrega 09

Las 14 fichas siguientes cubren las capas del almacén, el historial y los cambios incrementales. Si quieres empezar con ETL y ELT, sigue la propuesta de una hora del festival.

### Una primera hora en el festival

[RT-185 · 40 min](../practicas/RT-185.md) compara el mismo resumen con ETL y ELT. [RT-187 · 20 min](../practicas/RT-187.md) propone rastrear los ocho soles de una compra hasta una celda. Usa el grupo 06. Las dos fichas pueden resolverse por separado.

### Del origen al informe

| Pregunta práctica | Qué aprenderás | Fichas |
|---|---|---|
| ¿Llegó lo que esperaba? | Un contrato de datos fija campos, tipos y controles de aceptación. Compruébalo con un duplicado que conserva el conteo. | [RT-184](../practicas/RT-184.md) |
| ¿Dónde transformo? | En ETL transformas antes de cargar al destino de consumo. En ELT cargas primero y transformas dentro del destino. | [RT-185](../practicas/RT-185.md) |
| ¿Qué conservo y qué publico? | Distingue archivos de origen en un Data Lake, datos integrados en un Data Warehouse y una vista de área en un Data Mart. Valora cuándo basta una solución más pequeña. | [RT-186](../practicas/RT-186.md) · [EN-017](../practicas/EN-017.md) |
| ¿Qué indicador se verá afectado? | El linaje enlaza campos originales, reglas y métricas. Úsalo para limitar el recálculo de datos tardíos. | [RT-187](../practicas/RT-187.md) · [MP-032](../practicas/MP-032.md) |
| ¿Qué cambió desde el cierre? | Un registro de captura de cambios (CDC) identifica operaciones. Una carga idempotente deja el mismo resultado al repetirla. | [RT-188](../practicas/RT-188.md) · [RT-189](../practicas/RT-189.md) |
| ¿Qué zona correspondía ese día? | El historial SCD tipo 2 guarda una fila por versión. La clave de versión conecta el hecho con la dimensión correcta. | [RT-190](../practicas/RT-190.md) · [RT-191](../practicas/RT-191.md) · [RT-192](../practicas/RT-192.md) |
| ¿Qué parte reutilizo mañana? | Practica las capas bronce, plata y oro y construye un almacén local con un resumen reproducible. | [RT-193](../practicas/RT-193.md) · [MP-033](../practicas/MP-033.md) |
| ¿Qué pasa si falla el lote? | Decide qué versión se puede mostrar, cómo gestionar un conflicto y cuándo confirmar el nuevo corte. | [SE-016](../practicas/SE-016.md) |

## Cuándo pasar al siguiente tema

Elige una cifra y explica qué representa una fila en cada etapa. Introduce un error en una copia. Muestra el control que lo detecta y repite la carga corregida. Si puedes defender por qué mantendrías la versión anterior o publicarías la nueva, ya tienes una evidencia útil para tu trabajo como analista.

Puedes guardar esta evidencia en las notas de la ficha. Usa **Guardar para repasar** cuando el resultado coincida y todavía te cueste explicar por qué.

**Alcance de las simulaciones.** El registro de cambios viene preparado. No se activa CDC en un servidor. Las carpetas locales representan funciones de almacenamiento. El ejercicio de medallón usa Spark local o SQL y el almacén de referencia se crea en una base temporal. Desplegar y administrar infraestructura no es necesario para esta ruta.

[Entrega 19](ENTREGA_19.md) · [Entrega 18](ENTREGA_18.md) · [Entrega 17](ENTREGA_17.md) · [Entrega 16](ENTREGA_16.md) · [Entrega 15](ENTREGA_15.md) · [Entrega 14](ENTREGA_14.md) · [Entrega 13](ENTREGA_13.md) · [Entrega 12](ENTREGA_12.md) · [Entrega 11](ENTREGA_11.md) · [Entrega 10](ENTREGA_10.md) · [Entrega 09](ENTREGA_09.md) · [Plan general](RUTA.md) · [Índice](../README.md)
