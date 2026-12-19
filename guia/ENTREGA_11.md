# Entrega 11 · El viaje de una caja y el valor de una oferta

**50 actividades · 24 retos técnicos · 7 de razonamiento · 11 casos · 4 miniproyectos · 2 entrevistas · 2 simulaciones**

En **Relevo** un giro puede volver en dos partes. Vas a seguir las cajas y sus garantías desde cuatro archivos semanales hasta un informe de Power BI. En **Trama** la imprenta ha probado un vale de S/ 12. Ventas y Finanzas necesitan una recomendación basada en la misma población.

## ¿Por dónde empiezo con Azure?

Abre el [laboratorio de Azure](../azure/11/README.md). Elige el nivel por lo que puedes demostrar. La ruta local funciona con Python sin cuenta de Azure. Para la opción en la nube se incluyen los cuatro CSV semanales, los parámetros de Data Factory y tres scripts de Azure SQL Database. Los servicios pueden generar costos.

| Si hoy puedes… | Siguiente práctica |
|---|---|
| Leer CSV y consultar SQL | [RT-232 · Organiza las rutas del lago](../practicas/RT-232.md) |
| Distinguir origen y tabla de destino | [RT-234 · Configura una copia](../practicas/RT-234.md) |
| Validar la salida de una copia | [RT-236 · Evita duplicar el informe](../practicas/RT-236.md) |
| Repetir la carga y detectar un error de contenido | [MP-040 · Integra los tres servicios](../practicas/MP-040.md) |

Si quieres probar todo el circuito en local, ejecuta `python azure/11/simular.py --caso todos` desde la carpeta principal. Para practicar sin ver los diagnósticos de antemano, resuelve primero las fichas. En [INICIO.html](../INICIO.html) encontrarás un selector de nivel y una prueba de decisiones sobre la publicación.

## Cinco sesiones de una hora

| Área | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| Azure | Ubica los archivos y explica el flujo | [RT-232](../practicas/RT-232.md) · 40 min | [EN-021](../practicas/EN-021.md) · 20 min |
| Calidad | Detecta una asignación errónea y cuantifica un archivo corto | [RT-237](../practicas/RT-237.md) · 40 min | [RA-069](../practicas/RA-069.md) · 20 min |
| Power BI | Mide cumplimiento por giro y por caja | [RT-244](../practicas/RT-244.md) · 40 min | [RA-071](../practicas/RA-071.md) · 20 min |
| Conversión | Construye la curva y comprueba a quién incluir | [RT-250](../practicas/RT-250.md) · 40 min | [RA-073](../practicas/RA-073.md) · 20 min |
| Negocio | Decide si ampliarías el vale y defiende tu criterio | [CN-104](../practicas/CN-104.md) · 40 min | [EN-022](../practicas/EN-022.md) · 20 min |

Son combinaciones de fichas existentes. Las entrevistas y simulaciones se pueden practicar en voz alta y los encargos exploratorios admiten otras respuestas bien justificadas.

## Preparación

El [diccionario](../datos/README.md) incluye ocho CSV nuevos y 6 509 filas originales. Los cuatro CSV del laboratorio son particiones del consolidado de Relevo. Si ya cargaste los grupos 01 a 10, añade únicamente [la carga para SQL Server o Azure SQL](../datos/carga_11_sqlserver.sql) o [la de PostgreSQL](../datos/carga_11_postgresql.sql) en tu base de práctica. Para Azure se usa T-SQL.

Extrae el ZIP y abre el índice local. Importa tu respaldo en **Mi progreso**. Selecciona la entrega 11 para distinguir sus tres rutas. Hay 48 comprobaciones numéricas y 39 verificadores de tablas nuevos. Los controles revisan datos concretos. Para argumentación y supuestos usa la [rúbrica de casos](CASOS.md).

## Fundamentos de ingeniería y arquitectura · 12

Practicarás dos fichas de base, tres de transición y siete intermedias con Azure. Son categorías de práctica de esta biblioteca.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-232 · Cuatro archivos con el mismo nombre](../practicas/RT-232.md) | Azure Data Lake Storage Gen2 | Guiada | 40 min |
| [RT-233 · El catálogo que solo devolvía la primera semana](../practicas/RT-233.md) | Azure Data Factory y SQL | Guiada | 40 min |
| [RT-234 · Cinco columnas de origen y siete de destino](../practicas/RT-234.md) | Azure Data Factory y Azure SQL | Semiguiada | 45 min |
| [RT-235 · Todo está en verde y falta una devolución](../practicas/RT-235.md) | Azure Data Factory y SQL | Independiente | 45 min |
| [RT-236 · El problema de volver a darle a Ejecutar](../practicas/RT-236.md) | Azure SQL Database o SQL Server | Semiguiada | 50 min |
| [RT-237 · El destinatario equivocado](../practicas/RT-237.md) | Azure SQL Database y Python | Independiente | 40 min |
| [RT-238 · Una semana sin leer todo el mes](../practicas/RT-238.md) | Azure SQL Database o SQL Server | Independiente | 50 min |
| [RT-239 · La tabla que necesita Power BI](../practicas/RT-239.md) | Azure SQL Database y Power BI | Exploratoria | 55 min |
| [RT-240 · Dos copias a la vez, con qué precauciones](../practicas/RT-240.md) | Azure Data Factory | Exploratoria | 45 min |
| [MP-040 · Relevo · Una carga completa que puedes defender](../practicas/MP-040.md) | Azure Data Lake Storage, Data Factory y SQL Database | Semiguiada | 3–4 h |
| [EN-021 · Explícale la carga a una analista nueva](../practicas/EN-021.md) | Azure · Entrevista técnica | Independiente | 20 min |
| [SE-020 · La actualización se corta a las ocho](../practicas/SE-020.md) | Azure Data Factory y Azure SQL | Independiente | 60 min |

## Práctica técnica · 18

Trabaja SQL, Excel, Power Query, Power BI y Python. RT-253 tiene una alternativa SQL a PySpark. MP-043 introduce estadística con una simulación de la incertidumbre. Si prefieres un proyecto sin estadística, prueba [MP-042](../practicas/MP-042.md).

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-241 · La trampa de sumar envíos tras un cruce](../practicas/RT-241.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-242 · ¿Qué saldo mostraba cada cierre semanal?](../practicas/RT-242.md) | Python | Semiguiada | 55 min |
| [RT-243 · Una garantía, tres destinos para el dinero](../practicas/RT-243.md) | Excel | Semiguiada | 45 min |
| [RT-244 · La tasa que cambia cuando eliges otra unidad](../practicas/RT-244.md) | Power BI | Semiguiada | 40 min |
| [RT-245 · Un responsable y seis llamadas](../practicas/RT-245.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-246 · La antigüedad empieza en el vencimiento](../practicas/RT-246.md) | Excel y Power Query | Independiente | 45 min |
| [RT-247 · Los días en que volvió más de lo que salió](../practicas/RT-247.md) | SQL Server o PostgreSQL | Exploratoria | 50 min |
| [RT-248 · Los giros que nunca tocaron la mesa de devoluciones](../practicas/RT-248.md) | Python | Independiente | 45 min |
| [RT-249 · El embudo que perdía a quienes dijeron que no](../practicas/RT-249.md) | SQL Server o PostgreSQL | Semiguiada | 40 min |
| [RT-250 · Una conversión con denominador fijo](../practicas/RT-250.md) | Power BI | Semiguiada | 40 min |
| [RT-251 · Dos relojes en la imprenta](../practicas/RT-251.md) | Excel | Independiente | 50 min |
| [RT-252 · El precio de llegar un día tarde](../practicas/RT-252.md) | SQL Server o PostgreSQL | Exploratoria | 45 min |
| [RT-253 · La curva de aceptación en dos implementaciones](../practicas/RT-253.md) | PySpark o SQL | Semiguiada | 55 min |
| [RT-254 · El vale que casi se paga solo](../practicas/RT-254.md) | Excel | Exploratoria | 50 min |
| [RT-255 · El mínimo de cero que ocultaba las pérdidas](../practicas/RT-255.md) | Python | Independiente | 50 min |
| [MP-041 · Un tablero para devolver las garantías](../practicas/MP-041.md) | Power BI y SQL | Exploratoria | 2–3 h |
| [MP-042 · Dos rutas para tres zonas](../practicas/MP-042.md) | SQL Server o PostgreSQL | Independiente | 2–3 h |
| [MP-043 · ¿Repetimos la promoción?](../practicas/MP-043.md) | Python | Semiguiada | 2–3 h |

## Formación analítica · 20

Elige qué medir, fija el universo, confronta un argumento y recomienda una decisión. Los casos CN-098 a CN-100 plantean preguntas nuevas sobre los extractos históricos de Nintendo, Amazon y McDonald's. Las situaciones de trabajo son ficticias.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RA-069 · ¿Faltó una fila o faltó una caja?](../practicas/RA-069.md) | Razonamiento | Semiguiada | 20 min |
| [RA-070 · La última devolución no siempre cierra el giro](../practicas/RA-070.md) | Razonamiento | Independiente | 20 min |
| [RA-071 · Tres envíos con pesos muy distintos](../practicas/RA-071.md) | Razonamiento | Exploratoria | 20 min |
| [RA-072 · ¿Qué mide el día 28?](../practicas/RA-072.md) | Razonamiento | Independiente | 15 min |
| [RA-073 · Cinco días para decir que sí](../practicas/RA-073.md) | Razonamiento | Semiguiada | 20 min |
| [RA-074 · Cero días de espera y cero despachos](../practicas/RA-074.md) | Razonamiento | Exploratoria | 20 min |
| [RA-075 · ¿Creció quince por ciento?](../practicas/RA-075.md) | Razonamiento | Semiguiada | 20 min |
| [CN-098 · Software vendido por consola vendida](../practicas/CN-098.md) | Herramienta libre | Independiente | 40 min |
| [CN-099 · Un piso operativo para el grupo](../practicas/CN-099.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-100 · Un cambio de mezcla casi invisible](../practicas/CN-100.md) | Herramienta libre | Semiguiada | 35 min |
| [CN-101 · Una camioneta para seis destinos](../practicas/CN-101.md) | Herramienta libre | Independiente | 40 min |
| [CN-102 · ¿De dónde llegaron las cajas de esta semana?](../practicas/CN-102.md) | Herramienta libre | Exploratoria | 35 min |
| [CN-103 · El destino con más roturas](../practicas/CN-103.md) | Herramienta libre | Independiente | 45 min |
| [CN-104 · La promoción que gana clientes y pierde margen](../practicas/CN-104.md) | Herramienta libre | Independiente | 40 min |
| [CN-105 · La fecha que permite cerrar las dos ventanas](../practicas/CN-105.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-106 · El costo de los pedidos que siguen en cola](../practicas/CN-106.md) | Herramienta libre | Semiguiada | 40 min |
| [CN-107 · El promedio del canal más pequeño](../practicas/CN-107.md) | Herramienta libre | Exploratoria | 35 min |
| [CN-108 · ¿Qué línea merece un segundo experimento?](../practicas/CN-108.md) | Herramienta libre | Independiente | 50 min |
| [EN-022 · Una respuesta para ventas y otra para finanzas](../practicas/EN-022.md) | Entrevista de negocio | Exploratoria | 20 min |
| [SE-021 · La feria de impresos se adelanta](../practicas/SE-021.md) | Herramienta libre | Exploratoria | 60 min |

[Conservar mi avance](EMPIEZA.md) · [Plan de la biblioteca](RUTA.md) · [Índice acumulativo](../README.md)
