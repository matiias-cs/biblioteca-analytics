# Entrega 14 · El tablero y el experimento

**50 actividades · 24 retos técnicos · 7 de razonamiento · 10 casos de estudio · 6 miniproyectos · 2 entrevistas · 1 simulación**

Un gerente abre el archivo de conexión de **Butaca** y espera encontrar un informe terminado. Cuando por fin ve el tablero, la cifra de beneficio no coincide con Finanzas. Tu trabajo consiste en rastrear la diferencia desde Power BI hasta las particiones originales del lago.

En **Estela**, una invitación de bienvenida se asignó por sorteo. Para decidir si vale la pena mantenerla tendrás que comparar a personas con el mismo seguimiento, distinguir la oferta de la asistencia y comprobar si el resultado económico cambia con el horizonte.

## Elige una entrada

| Si hoy te interesa… | Primero | Después |
|---|---|---|
| Conectar Azure SQL a Power BI | [RT-304 · El PBIDS](../practicas/RT-304.md) | [Laboratorio de Butaca](../azure/14/README.md) |
| Entender una actualización incremental | [RT-308 · Prueba distintas ventanas](../cuadernos/RT-308.ipynb) | [SE-024 · Incidente en tres rondas](../practicas/SE-024.md) |
| Subir el nivel de SQL | [RT-318 · Meses sin sesiones](../practicas/RT-318.md) | [RT-327 · Secuencias con LAG](../practicas/RT-327.md) |
| Entrenar Excel y Power BI | [RT-319 · Cruces por dos claves](../practicas/RT-319.md) | [MP-058 · Cobro y fidelización](../practicas/MP-058.md) |
| Practicar estadística | [RT-320 · Seguimiento incompleto](../cuadernos/RT-320.ipynb) | [RT-324 · Repetir el sorteo](../cuadernos/RT-324.ipynb) |
| Resolver un caso sin receta | [CN-135 · Captación](../practicas/CN-135.md) | [MP-056 · El horizonte de decisión](../cuadernos/MP-056.ipynb) |

## Antes de abrir tu primera práctica

Extrae todo el ZIP en una carpeta nueva y abre [INICIO.html](../INICIO.html). En **Mi progreso**, importa el archivo JSON que exportaste de la edición anterior. Conserva tus cuadernos resueltos aparte. El respaldo del índice incluye notas y estados, pero el código vive en tus archivos.

- Los [nueve CSV del grupo 14](../datos/README.md) suman 9 102 filas simuladas. Para SQL elige [PostgreSQL](../datos/carga_14_postgresql.sql) o [SQL Server y Azure SQL](../datos/carga_14_sqlserver.sql). Basta cargar el grupo 14 una vez en tu base de práctica para este bloque.
- Los [diez cuadernos](../cuadernos/README.md) traen consigna, datos y verificación. Para RT-313 necesitas PySpark y Java. RT-324 emplea NumPy. RT-325 se trabaja como script para comparar memoria y tiempos.
- El laboratorio incluye una plantilla PBIDS con servidor ficticio, un filtro de Power Query, una vista T-SQL y cinco particiones de entrada. Puedes practicar en local sin una cuenta de Azure. Los informes de Power BI y libros de Excel forman parte de tu trabajo.
- Practica primero sin abrir las soluciones. Hay 49 controles numéricos y 48 verificadores de tablas. En la entrevista abierta compara tu respuesta con los criterios propuestos. No hace falta usar el mismo método que la referencia.

## Cinco sesiones de una hora

| Tema | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| Azure SQL | Reconoce la conexión y explica qué falta | [RT-304](../practicas/RT-304.md) · 40 min | [EN-029](../practicas/EN-029.md) · 20 min |
| Power BI | Comprueba el aforo y defiende el indicador | [RT-312](../practicas/RT-312.md) · 40 min | [RA-090](../practicas/RA-090.md) · 20 min |
| Excel | Revisa anulaciones y funciones omitidas | [RT-314](../practicas/RT-314.md) · 40 min | [RA-091](../practicas/RA-091.md) · 20 min |
| Cohortes | Distingue ausencia de uso y cancelación | [RT-319](../practicas/RT-319.md) · 40 min | [RA-096](../practicas/RA-096.md) · 20 min |
| Decisiones | Cuestiona una intervención con datos | [CN-139](../practicas/CN-139.md) · 40 min | [EN-030](../practicas/EN-030.md) · 20 min |

## Ingeniería y arquitectura · 12 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-304 · Descargué un PBIDS, ¿y mi tablero?](../practicas/RT-304.md) | Azure SQL Database y Power BI | Guiada | 40 min |
| [RT-305 · La recaudación cambia el lunes](../practicas/RT-305.md) | Azure SQL Database, Power BI y Python | Semiguiada | 50 min |
| [RT-306 · La medianoche contada dos veces](../practicas/RT-306.md) | Azure SQL Database o PostgreSQL | Independiente | 45 min |
| [RT-307 · Dos promesas para la misma página](../practicas/RT-307.md) | Azure SQL Database y Power BI | Exploratoria | 40 min |
| [RT-308 · ¿Basta con refrescar tres días?](../practicas/RT-308.md) | Azure SQL Database, Power BI y Python | Exploratoria | 55 min |
| [RT-309 · Que el filtro viaje al origen](../practicas/RT-309.md) | Azure SQL Database y Power BI | Semiguiada | 50 min |
| [RT-310 · Hay una quinta carpeta en el lago](../practicas/RT-310.md) | Azure Data Factory y Azure Data Lake Storage Gen2 | Independiente | 45 min |
| [RT-311 · El aforo se multiplicó en el almacén](../practicas/RT-311.md) | Azure SQL Database o PostgreSQL | Independiente | 55 min |
| [MP-053 · Del archivo de conexión al informe de taquilla](../practicas/MP-053.md) | Azure SQL Database y Power BI | Independiente | 2–3 h |
| [MP-054 · Reparar solo los días afectados](../practicas/MP-054.md) | Azure Data Factory, Azure Data Lake Storage Gen2 y Azure SQL | Exploratoria | 3–4 h |
| [EN-029 · La conexión no es el informe](../practicas/EN-029.md) | Azure SQL Database y Power BI | Independiente | 20 min |
| [SE-024 · La utilidad que duró una reunión](../practicas/SE-024.md) | Azure SQL Database y Power BI | Independiente | 60 min |

## Práctica técnica · 20 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-312 · ¿Qué porcentaje de la sala está ocupado?](../practicas/RT-312.md) | Power BI | Guiada | 40 min |
| [RT-313 · Pocas salas y muchos movimientos](../practicas/RT-313.md) | PySpark | Semiguiada | 60 min |
| [RT-314 · La reversa no es otra venta](../practicas/RT-314.md) | Excel | Semiguiada | 40 min |
| [RT-315 · La marquesina de las tres mejores](../practicas/RT-315.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-316 · La última fila a cinco soles](../practicas/RT-316.md) | Python | Exploratoria | 50 min |
| [RT-317 · El tablero que se congela de vez en cuando](../practicas/RT-317.md) | Power BI | Independiente | 45 min |
| [RT-318 · Los socios que desaparecieron del cobro](../practicas/RT-318.md) | SQL Server o PostgreSQL | Semiguiada | 50 min |
| [RT-319 · Buscar la primera sesión en el mes correcto](../practicas/RT-319.md) | Excel | Guiada | 40 min |
| [RT-320 · Hasta dónde llega la curva](../practicas/RT-320.md) | Python | Semiguiada | 60 min |
| [RT-321 · El triángulo que debe quedar en blanco](../practicas/RT-321.md) | Power BI | Independiente | 55 min |
| [RT-322 · El saldo de socios al cerrar el mes](../practicas/RT-322.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-323 · ¿Cuánto queda de cada alta?](../practicas/RT-323.md) | Excel | Independiente | 50 min |
| [RT-324 · Vuelve a sortear las invitaciones](../practicas/RT-324.md) | Python | Exploratoria | 60 min |
| [RT-325 · Un proceso de facturación con memoria limitada](../practicas/RT-325.md) | Python | Independiente | 50 min |
| [RT-326 · El mes en que se paga la captación](../practicas/RT-326.md) | Python | Exploratoria | 50 min |
| [RT-327 · Dos meses sin entrar](../practicas/RT-327.md) | SQL Server o PostgreSQL | Independiente | 55 min |
| [MP-055 · Dos cambios de cartelera por semana](../practicas/MP-055.md) | Python y Excel | Independiente | 2–3 h |
| [MP-056 · ¿Cambiaría la decisión si esperas seis meses?](../practicas/MP-056.md) | Python y Power BI | Exploratoria | 2–3 h |
| [MP-057 · Una alerta antes de la baja](../practicas/MP-057.md) | Python | Independiente | 2–3 h |
| [MP-058 · La factura y el tablero de fidelización](../practicas/MP-058.md) | SQL Server o PostgreSQL y Power BI | Independiente | 3–4 h |

## Formación analítica · 18 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RA-090 · La foto del estreno](../practicas/RA-090.md) | Análisis de negocio | Independiente | 20 min |
| [RA-091 · ¿Por qué faltan cuatro funciones?](../practicas/RA-091.md) | Análisis de negocio | Semiguiada | 20 min |
| [RA-092 · Una cifra para cada reloj](../practicas/RA-092.md) | Análisis de negocio | Exploratoria | 25 min |
| [RA-093 · La cohorte demasiado joven](../practicas/RA-093.md) | Análisis de negocio | Independiente | 20 min |
| [RA-094 · Quien acepta la invitación](../practicas/RA-094.md) | Análisis de negocio | Exploratoria | 20 min |
| [RA-095 · El aumento que cuesta dinero](../practicas/RA-095.md) | Análisis de negocio | Independiente | 25 min |
| [RA-096 · El mes que no fue gratis](../practicas/RA-096.md) | Análisis de negocio | Semiguiada | 20 min |
| [CN-130 · ¿Cerrar la función de tarde?](../practicas/CN-130.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-131 · La tarifa del matiné](../practicas/CN-131.md) | Herramienta libre | Semiguiada | 40 min |
| [CN-132 · Un sol por cada entrada](../practicas/CN-132.md) | Herramienta libre | Independiente | 40 min |
| [CN-133 · ¿Castigamos a la app?](../practicas/CN-133.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-134 · Solo podemos acelerar una página](../practicas/CN-134.md) | Herramienta libre | Independiente | 45 min |
| [CN-135 · La campaña que gana en volumen](../practicas/CN-135.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-136 · Trescientas sillas para la bienvenida](../practicas/CN-136.md) | Herramienta libre | Independiente | 40 min |
| [CN-137 · ¿Precio o contenido?](../practicas/CN-137.md) | Herramienta libre | Exploratoria | 40 min |
| [CN-138 · El plan barato que recauda menos](../practicas/CN-138.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-139 · El mensaje del mes uno](../practicas/CN-139.md) | Herramienta libre | Independiente | 40 min |
| [EN-030 · El titular de cinco puntos](../practicas/EN-030.md) | Entrevista analítica | Exploratoria | 20 min |

[Guía de práctica](EMPIEZA.md) · [Índice general](../README.md)
