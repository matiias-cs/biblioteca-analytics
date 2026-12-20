# Entrega 13 · ¿Qué informe te atreves a publicar?

**50 actividades · 24 retos técnicos · 7 de razonamiento · 10 casos de estudio · 5 miniproyectos · 3 entrevistas · 1 simulación**

En **Muelle**, Rutas, Bultos y Peajes llegan por separado. Al abrir una carpeta ves tres archivos, pero el informe de ese día nunca llegó a Finanzas. Reconstruye el cierre, prueba cómo recuperarlo y calcula el margen de viajes que comparten clientes.

En **Torno**, los inspectores revisan más equipos de alto riesgo. Averigua si la cifra que alarmó a Ventas representa a toda la fábrica. Después decide hasta dónde ampliar las revisiones con un presupuesto limitado.

## Elige tu primera partida

| Si quieres… | Empieza por | Después prueba |
|---|---|---|
| Practicar Azure sin desplegar recursos | [El laboratorio de Muelle](../azure/13/README.md) | [SE-023 · Incidente en tres rondas](../practicas/SE-023.md) |
| Abrir Jupyter y resolver un problema | [RT-281 · Copias que parecen correctas](../cuadernos/RT-281.ipynb) | [RT-297 · Estimación de fallas](../cuadernos/RT-297.ipynb) |
| Subir de nivel en SQL | [RT-285 · Una unión que infla el ingreso](../practicas/RT-285.md) | [RT-288 · Reparto exacto](../practicas/RT-288.md) |
| Pasar de Excel a Power BI | [RT-296 · Nulos y tasas](../practicas/RT-296.md) | [MP-052 · Panel de calidad](../practicas/MP-052.md) |
| Poner a prueba tu criterio | [CN-125 · Una atribución apresurada](../practicas/CN-125.md) | [MP-051 · Ocho bloques de inspección](../cuadernos/MP-051.ipynb) |

## Preparación

Extrae el ZIP completo en una carpeta nueva y abre [INICIO.html](../INICIO.html). Si ya registraste avances, exporta tu progreso en la versión anterior e impórtalo en la nueva. Guarda aparte tus cuadernos resueltos. El archivo de progreso contiene tus estados, no el código de tus celdas.

- El [grupo 13](../datos/README.md) tiene 8 tablas simuladas y 8 437 filas. Para SQL elige [PostgreSQL](../datos/carga_13_postgresql.sql) o [SQL Server y Azure SQL](../datos/carga_13_sqlserver.sql) y ejecuta una sola carga del grupo en una base de práctica.
- Hay [nueve cuadernos nuevos](../cuadernos/README.md). RT-292 requiere PySpark y Java. En RT-293 la lectura por bloques se practica en un script. Las tareas de Excel y Power BI parten de las tablas incluidas y tú construyes el informe.
- Prueba primero tu propia solución. Hay 48 comprobaciones numéricas y 44 controles de tablas en este bloque. Las dos entrevistas abiertas se evalúan con criterios de referencia.
- Las etiquetas de habilidad nueva y de subida de nivel indican cuándo el objetivo va más allá de consolidar lo aprendido. Las soluciones y las pistas quedan separadas de la consigna.

## Cinco sesiones de una hora

| Tema | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| Azure | Comprueba una entrega y explica la ausencia | [RT-280](../practicas/RT-280.md) · 40 min | [EN-026](../practicas/EN-026.md) · 20 min |
| Excel | Distingue cobertura y mezcla de riesgo | [RT-296](../practicas/RT-296.md) · 40 min | [RA-086](../practicas/RA-086.md) · 20 min |
| Power BI | Defiende el total de viajes compartidos | [RT-291](../practicas/RT-291.md) · 40 min | [EN-027](../practicas/EN-027.md) · 20 min |
| Negociación | Elige una promesa de entrega medible | [CN-120](../practicas/CN-120.md) · 40 min | [RA-083](../practicas/RA-083.md) · 20 min |
| Muestreo | Revisa los ceros y cuestiona la selección | [RT-302](../practicas/RT-302.md) · 40 min | [EN-028](../practicas/EN-028.md) · 20 min |

## Ingeniería y arquitectura · 12 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-280 · ¿Llegaron los tres archivos?](../practicas/RT-280.md) | Azure Data Lake Storage Gen2 y Azure Data Factory | Guiada | 40 min |
| [RT-281 · La copia en verde que no cuadra](../practicas/RT-281.md) | Azure Data Factory y Python | Semiguiada | 50 min |
| [RT-282 · La última fuente marca la hora](../practicas/RT-282.md) | Azure SQL Database o PostgreSQL | Independiente | 55 min |
| [RT-283 · Los minutos que no se ven en el informe](../practicas/RT-283.md) | Azure Data Factory | Semiguiada | 35 min |
| [RT-284 · Un reintento borró un cierre bueno](../practicas/RT-284.md) | Azure SQL Database o PostgreSQL | Independiente | 45 min |
| [RT-285 · Un viaje con demasiados peajes](../practicas/RT-285.md) | Azure SQL Database o PostgreSQL | Semiguiada | 55 min |
| [RT-286 · Diez minutos para una sola fuente](../practicas/RT-286.md) | Azure Data Factory y Python | Exploratoria | 50 min |
| [RT-287 · Dos ejecuciones llaman a la misma puerta](../practicas/RT-287.md) | Azure SQL Database | Independiente | 45 min |
| [MP-048 · Un cierre que sabe esperar](../practicas/MP-048.md) | Azure Data Factory, Azure Data Lake Storage Gen2 y Azure SQL | Independiente | 2–3 h |
| [MP-049 · Un almacén para los viajes vacíos](../practicas/MP-049.md) | Azure SQL Database y Power BI | Exploratoria | 3–4 h |
| [EN-026 · Explica el día 8 en noventa segundos](../practicas/EN-026.md) | Azure Data Factory | Independiente | 20 min |
| [SE-023 · El cierre de las tres carpetas](../practicas/SE-023.md) | Azure Data Factory y Azure SQL Database | Independiente | 60 min |

## Práctica técnica · 19 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-288 · A quién le toca el último céntimo](../practicas/RT-288.md) | SQL Server o PostgreSQL | Independiente | 60 min |
| [RT-289 · Los viajes que salen en rojo](../practicas/RT-289.md) | Excel | Guiada | 40 min |
| [RT-290 · Kilos o paquetes, ¿quién paga?](../practicas/RT-290.md) | Python | Exploratoria | 60 min |
| [RT-291 · El total de viajes se niega a sumar](../practicas/RT-291.md) | Power BI | Independiente | 40 min |
| [RT-292 · Menos filas en tránsito](../practicas/RT-292.md) | PySpark | Semiguiada | 60 min |
| [RT-293 · Que quepa en memoria](../practicas/RT-293.md) | Python | Independiente | 45 min |
| [RT-294 · Un recargo y dos redondeos](../practicas/RT-294.md) | Power BI | Exploratoria | 50 min |
| [RT-295 · Una lupa para cada estrato](../practicas/RT-295.md) | SQL Server o PostgreSQL | Semiguiada | 45 min |
| [RT-296 · La celda vacía que cambia la tasa](../practicas/RT-296.md) | Excel | Guiada | 40 min |
| [RT-297 · Una muestra con la balanza inclinada](../practicas/RT-297.md) | Python | Semiguiada | 50 min |
| [RT-298 · Cuando el segmentador mueve el denominador](../practicas/RT-298.md) | Power BI | Independiente | 45 min |
| [RT-299 · La trampa de los modelos](../practicas/RT-299.md) | SQL Server o PostgreSQL | Exploratoria | 50 min |
| [RT-300 · Si faltara una semana](../practicas/RT-300.md) | Python | Exploratoria | 45 min |
| [RT-301 · ¿Cuánto cuesta terminar la revisión?](../practicas/RT-301.md) | Excel | Semiguiada | 50 min |
| [RT-302 · Un cero que merece otra mirada](../practicas/RT-302.md) | SQL Server o PostgreSQL | Independiente | 40 min |
| [RT-303 · Dos fallas escondidas en la tanda](../practicas/RT-303.md) | Python | Exploratoria | 55 min |
| [MP-050 · La tarifa que rescata 25 viajes](../practicas/MP-050.md) | Python y Excel | Independiente | 2–3 h |
| [MP-051 · La maleta del inspector](../practicas/MP-051.md) | Python y Power BI | Exploratoria | 3–4 h |
| [MP-052 · Un panel que explique la muestra](../practicas/MP-052.md) | SQL Server o PostgreSQL y Power BI | Independiente | 2–3 h |

## Formación analítica · 19 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RA-083 · Dos informes de puntualidad](../practicas/RA-083.md) | Razonamiento | Independiente | 20 min |
| [RA-084 · ¿El Norte debería cerrar?](../practicas/RA-084.md) | Razonamiento | Exploratoria | 25 min |
| [RA-085 · ¿Cliente rentable o viaje rentable?](../practicas/RA-085.md) | Razonamiento | Independiente | 20 min |
| [RA-086 · Cuatro equipos de cada diez](../practicas/RA-086.md) | Razonamiento | Semiguiada | 20 min |
| [RA-087 · Dos talleres empatados](../practicas/RA-087.md) | Razonamiento | Exploratoria | 20 min |
| [RA-088 · La cifra que no puedes prometer](../practicas/RA-088.md) | Razonamiento | Independiente | 20 min |
| [RA-089 · El indicador que premia revisar menos](../practicas/RA-089.md) | Razonamiento | Exploratoria | 25 min |
| [CN-120 · Negociar diez minutos más](../practicas/CN-120.md) | Herramienta libre | Independiente | 40 min |
| [CN-121 · El margen que nunca llegó al comité](../practicas/CN-121.md) | Herramienta libre | Exploratoria | 50 min |
| [CN-122 · El piloto de retornos vacíos](../practicas/CN-122.md) | Herramienta libre | Semiguiada | 45 min |
| [CN-123 · La cuenta que pide un descuento](../practicas/CN-123.md) | Herramienta libre | Independiente | 50 min |
| [CN-124 · Un único tablero para dos equipos](../practicas/CN-124.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-125 · ¿Empeoró la segunda mitad?](../practicas/CN-125.md) | Herramienta libre | Independiente | 45 min |
| [CN-126 · Un técnico para cuatro ciudades](../practicas/CN-126.md) | Herramienta libre | Exploratoria | 40 min |
| [CN-127 · El presupuesto del próximo sorteo](../practicas/CN-127.md) | Herramienta libre | Semiguiada | 50 min |
| [CN-128 · La cola de reparaciones](../practicas/CN-128.md) | Herramienta libre | Independiente | 40 min |
| [CN-129 · La multa por exceso de minutos](../practicas/CN-129.md) | Herramienta libre | Exploratoria | 45 min |
| [EN-027 · Explícale el total al director comercial](../practicas/EN-027.md) | Comunicación | Independiente | 20 min |
| [EN-028 · ¿De qué dato desconfiarías primero?](../practicas/EN-028.md) | Entrevista analítica | Exploratoria | 20 min |

[Guía de práctica](EMPIEZA.md) · [Índice general](../README.md)
