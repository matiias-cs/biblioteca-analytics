# Entrega 16 · Repara, de la API al reporte

**51 actividades nuevas** · 786 de 1040 en la biblioteca · 254 pendientes

Una cadena de talleres recibe mensajes repetidos, corrige reparaciones de semanas anteriores y registra depósitos en varias cuotas. Tu objetivo es producir un cierre que se pueda repetir, explicar y detener a tiempo si la información llega incompleta.

[Laboratorio de Repara](../laboratorio/16/README.md) · [Diccionario de datos](../datos/README.md) · [Guía para conservar tu avance](EMPIEZA.md)

## Seis rutas de práctica

| Enfoque | Empieza aquí | Prueba de dominio |
|---|---|---|
| Integración mediante APIs | [Tu primer GET en Jupyter](../cuadernos/RT-353.ipynb) | [Controla tres errores con respuesta HTTP 200](../practicas/RT-356.md) |
| Limpieza, transformación y calidad | [Normaliza códigos](../cuadernos/RT-361.ipynb) | [Escribe pruebas de regresión](../cuadernos/MP-067.ipynb) |
| ETL | [Elige la versión correcta](../practicas/RT-357.md) | [Integra la API, SQLite y la publicación](../cuadernos/MP-065.ipynb) |
| Modelado de datos | [Corrige una unión que multiplica ingresos](../practicas/RT-365.md) | [Modela cuatro hechos relacionados](../practicas/MP-066.md) |
| VBA y macros | [Graba y simplifica una macro](../practicas/RT-371.md) | [Valida el contenido antes de emitir un PDF](../practicas/MP-069.md) |
| Automatización de procesos y reportes | [Reporte por terminal](../practicas/RT-370.md) | [Resuelve el incidente de cierre](../practicas/SE-026.md) |

**Si tienes una hora**, elige una sesión de abajo. **Si prefieres trabajar de principio a fin**, sigue RT-353, RT-354, RT-357, RT-361 a RT-363, MP-065, MP-066, RT-371 a RT-377 y SE-026. Para empezar directamente por VBA o Power BI usa el parte de referencia. Para practicar el ETL, resérvalo hasta la conciliación.

Extrae el ZIP completo. El servidor de práctica funciona en tu equipo sin claves externas. Para configurar el libro de Excel de escritorio, guarda una copia .xlsm e importa [InicioRepara.bas](../laboratorio/16/InicioRepara.bas) según la guía. Las soluciones quedan separadas. En SQL elige una sola carga para tu motor en una base de práctica. [PostgreSQL](../datos/carga_16_postgresql.sql) · [SQL Server o Azure SQL](../datos/carga_16_sqlserver.sql).

Para validar tu ETL sin consultar la solución, prepara tus tres CSV y ejecuta `python laboratorio/16/verificar_entrega.py mi_entrega` desde la raíz. El [laboratorio](../laboratorio/16/README.md) incluye las columnas requeridas.

El bloque tiene 10 cuadernos, 50 preguntas numéricas y 47 verificadores de tablas. No se puntúan automáticamente el diseño del modelo, la calidad de una explicación ni la legibilidad de un PDF. Para revisarlos exige que una segunda persona pueda reconstruir la cifra, identificar el periodo y saber cuándo se debe frenar una actualización.

## Cinco sesiones de una hora

| Tema | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| API | Distingue eventos y trabajos del taller | [RT-353](../practicas/RT-353.md) · 40 min | [RA-105](../practicas/RA-105.md) · 20 min |
| ETL | Justifica la versión de un cierre | [RT-357](../practicas/RT-357.md) · 40 min | [EN-033](../practicas/EN-033.md) · 20 min |
| Limpieza | Explica fallos y exclusiones | [RT-361](../practicas/RT-361.md) · 40 min | [RA-107](../practicas/RA-107.md) · 20 min |
| VBA | Comprueba el alcance del reporte | [RT-372](../practicas/RT-372.md) · 40 min | [RA-112](../practicas/RA-112.md) · 20 min |
| Cobros | Reconcilia depósitos y órdenes | [RT-368](../practicas/RT-368.md) · 40 min | [RA-110](../practicas/RA-110.md) · 20 min |

## Ingeniería y arquitectura · 12 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-353 · Tu primera petición al taller](../practicas/RT-353.md) | Python · API REST | Semiguiada | 40 min |
| [RT-354 · Veinte páginas sin adivinar el cursor](../practicas/RT-354.md) | Python · API REST | Independiente | 50 min |
| [RT-355 · El servidor te pide un segundo](../practicas/RT-355.md) | Python · API REST | Semiguiada | 45 min |
| [RT-356 · Tres respuestas 200 que no merecen confianza](../practicas/RT-356.md) | Python · API REST | Exploratoria | 55 min |
| [RT-357 · La revisión que llegó antes que su copia](../practicas/RT-357.md) | SQL Server o PostgreSQL | Independiente | 40 min |
| [RT-358 · La carga se detiene entre dos tablas](../practicas/RT-358.md) | Python y SQLite | Independiente | 60 min |
| [RT-359 · El archivo intermedio que sí llega a Azure](../practicas/RT-359.md) | Azure Data Factory · API REST | Exploratoria | 50 min |
| [RT-360 · La tarifa cambia a mitad del mes](../practicas/RT-360.md) | Azure SQL Database o PostgreSQL | Independiente | 50 min |
| [MP-065 · Una API, dos salidas y un cierre recuperable](../practicas/MP-065.md) | Python · API REST y SQLite | Independiente | 3–4 h |
| [MP-066 · Modelo dimensional para tres equipos](../practicas/MP-066.md) | Azure SQL Database y Power BI | Exploratoria | 3–4 h |
| [EN-033 · Defiende tu estrategia de reintentos](../practicas/EN-033.md) | API REST y ETL | Independiente | 20 min |
| [SE-026 · Faltan veinte minutos y el cierre tiene un hueco](../practicas/SE-026.md) | API REST, ETL y Excel VBA | Exploratoria | 60 min |

## Práctica técnica · 21 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-361 · El mismo taller con cuatro grafías](../practicas/RT-361.md) | Python | Semiguiada | 40 min |
| [RT-362 · El 5 de mayo no resuelve la ambigüedad](../practicas/RT-362.md) | Python | Independiente | 45 min |
| [RT-363 · Una orden en tres colas](../practicas/RT-363.md) | Python | Independiente | 50 min |
| [RT-364 · El catálogo debe fallar en voz alta](../practicas/RT-364.md) | Excel · Power Query | Semiguiada | 50 min |
| [RT-365 · Las tres tablas que casi duplican el ingreso](../practicas/RT-365.md) | SQL Server o PostgreSQL | Exploratoria | 55 min |
| [RT-366 · El cobro que cruzó de cliente](../practicas/RT-366.md) | Power BI | Independiente | 55 min |
| [RT-367 · Tacna sigue teniendo una meta](../practicas/RT-367.md) | Power BI | Exploratoria | 55 min |
| [RT-368 · Una devolución también es un movimiento](../practicas/RT-368.md) | SQL Server o PostgreSQL | Independiente | 40 min |
| [RT-369 · La lista de cobro que se arma sola](../practicas/RT-369.md) | Python | Exploratoria | 45 min |
| [RT-370 · Un reporte que se ejecuta desde la terminal](../practicas/RT-370.md) | Python | Independiente | 55 min |
| [RT-371 · Graba una macro y quítale el ruido](../practicas/RT-371.md) | Excel VBA | Guiada | 35 min |
| [RT-372 · Un filtro no borra órdenes](../practicas/RT-372.md) | Excel VBA | Semiguiada | 40 min |
| [RT-373 · La semana se elige en una celda](../practicas/RT-373.md) | Excel VBA | Independiente | 45 min |
| [RT-374 · No vuelvas a pintar 365 veces](../practicas/RT-374.md) | Excel VBA | Independiente | 50 min |
| [RT-375 · Una ejecución fallida también deja rastro](../practicas/RT-375.md) | Excel VBA | Exploratoria | 45 min |
| [RT-376 · Un PDF que no pisa el del viernes](../practicas/RT-376.md) | Excel VBA | Semiguiada | 40 min |
| [RT-377 · El botón que debe decir «detente»](../practicas/RT-377.md) | Excel VBA | Exploratoria | 55 min |
| [MP-067 · Pruebas que viajan con la limpieza](../practicas/MP-067.md) | Python | Independiente | 2–3 h |
| [MP-068 · Cierre semanal con un botón](../practicas/MP-068.md) | Excel VBA | Independiente | 2–3 h |
| [MP-069 · Control de calidad antes de emitir el PDF](../practicas/MP-069.md) | Excel VBA | Exploratoria | 2–3 h |
| [MP-070 · Informe de operaciones con actualización controlada](../practicas/MP-070.md) | Power BI y Power Query | Exploratoria | 3–4 h |

## Formación analítica · 18 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RA-105 · ¿Se procesaron 600 reparaciones?](../practicas/RA-105.md) | Análisis de negocio | Independiente | 20 min |
| [RA-106 · ¿Qué versión conocías ese día?](../practicas/RA-106.md) | Análisis de negocio | Exploratoria | 25 min |
| [RA-107 · El porcentaje depende de la pregunta](../practicas/RA-107.md) | Análisis de negocio | Semiguiada | 20 min |
| [RA-108 · El coste ya estaba en la tabla](../practicas/RA-108.md) | Análisis de negocio | Independiente | 20 min |
| [RA-109 · Llegar justo a tiempo también cuenta](../practicas/RA-109.md) | Análisis de negocio | Semiguiada | 20 min |
| [RA-110 · Cero cobrado y cero pendiente](../practicas/RA-110.md) | Análisis de negocio | Exploratoria | 20 min |
| [RA-111 · Una semana excelente no paga la siguiente](../practicas/RA-111.md) | Análisis de negocio | Independiente | 20 min |
| [RA-112 · ¿Es mejor promediar los promedios?](../practicas/RA-112.md) | Análisis de negocio | Independiente | 20 min |
| [CN-149 · El proveedor factura cada respuesta](../practicas/CN-149.md) | Herramienta libre | Exploratoria | 40 min |
| [CN-150 · Tres órdenes más, muchos más cambios](../practicas/CN-150.md) | Herramienta libre | Independiente | 55 min |
| [CN-151 · ¿Cuánto podrías publicar al tercer lote?](../practicas/CN-151.md) | Herramienta libre | Independiente | 55 min |
| [CN-152 · La auditoría de una venta multiplicada](../practicas/CN-152.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-153 · Una devolución no es un impago total](../practicas/CN-153.md) | Herramienta libre | Independiente | 45 min |
| [CN-154 · El semáforo que olvida una sede](../practicas/CN-154.md) | Herramienta libre | Exploratoria | 40 min |
| [CN-155 · El taller gana diez minutos](../practicas/CN-155.md) | Herramienta libre | Semiguiada | 45 min |
| [CN-156 · Los repuestos que no entraron al informe](../practicas/CN-156.md) | Herramienta libre | Exploratoria | 60 min |
| [CN-157 · El correo del lunes necesita un dueño](../practicas/CN-157.md) | Herramienta libre | Exploratoria | 55 min |
| [EN-034 · ¿Por qué cambió el margen?](../practicas/EN-034.md) | Comunicación y control de reportes | Independiente | 20 min |

[Guía de práctica](EMPIEZA.md) · [Índice general](../README.md)
