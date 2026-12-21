# Entrega 17 · Tres negocios, tres decisiones

**51 actividades nuevas** · 837 de 1 040 en la biblioteca · 203 pendientes

Puedes empezar por cualquiera de los tres negocios. Para practicar sin instalar nada, extrae todo el ZIP y abre `INICIO.html`. Pulsa **Simular revisiones**. Prueba un cupo de 200 plazas, elige el puntaje mínimo con el primer lote y comprueba si la misma regla aguanta el segundo.

| Negocio | La decisión | Empieza aquí | Para profundizar |
|---|---|---|---|
| Ámbar · Jugos | ¿Qué informes siguen siendo válidos si falla una fuente? | [Mapa de activos](../practicas/RT-378.md) | [Guardia con tres incidentes](../practicas/SE-027.md) |
| Tándem · Salas de ensayo | ¿Cuántas bandas pueden ensayar sin pisarse? | [Cruces en SQL](../practicas/RT-386.md) | [Optimiza la agenda](../cuadernos/MP-074.ipynb) |
| Linterna · Subtítulos | ¿Qué errores dejas pasar con un presupuesto fijo? | [Matriz en Jupyter](../cuadernos/RT-394.ipynb) | [Prueba nueve cupos](../cuadernos/MP-075.ipynb) |

## Elige la práctica de hoy

- **En 20 minutos** puedes defender una decisión en [EN-037](../practicas/EN-037.md). Prueba a cambiar de postura manteniendo las mismas cifras.
- **Para Excel y Power BI**, corrige el horario en [RT-387](../practicas/RT-387.md), compara las dos tasas de [RT-391](../practicas/RT-391.md) y calcula el potencial de [RT-392](../practicas/RT-392.md).
- **Para SQL avanzado**, compara una reserva anidada de [RT-389](../practicas/RT-389.md) con las dos estrategias de [RT-393](../practicas/RT-393.md). Mide tiempos solo después de comprobar la igualdad.
- **Para Python y PySpark**, trabaja el barrido de [RT-388](../cuadernos/RT-388.ipynb) o el plan físico de [RT-384](../cuadernos/RT-384.ipynb). Este último necesita Java y PySpark. Los otros nueve cuadernos utilizan pandas.
- **Para Azure intermedio**, usa el [laboratorio de Ámbar](../azure/17/README.md). Comienza en local. Hay un ensayo reproducible con seis escenarios y una variante para un entorno de práctica.
- **Para practicar sin pistas**, abre el [caso del local](../practicas/CN-162.md) o la [carta al cliente](../practicas/CN-165.md). En el índice local activa «Sin pistas» antes de comenzar.

El bloque incorpora 25 retos técnicos, 8 de razonamiento, 8 casos de negocio, 6 miniproyectos, 3 entrevistas y 1 simulación. Las 51 actividades incluyen una pregunta numérica y 43 permiten comprobar una tabla CSV. La corrección automática comprueba las cifras. Para evaluar tu criterio usa la solución orientativa después de tomar una decisión.

[Diccionario de los nueve CSV](../datos/README.md) · [Carga en PostgreSQL](../datos/carga_17_postgresql.sql) · [Carga en SQL Server o Azure SQL](../datos/carga_17_sqlserver.sql) · [Conservar tu avance](EMPIEZA.md)

Ejecuta solo la carga del motor elegido en una base de práctica. Si resuelves una ficha con CSV o Jupyter, puedes saltarte la carga SQL. Las consultas recursivas vienen en versiones separadas para cada motor.

## Cinco sesiones de una hora

| Tema | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| Linaje | Ubica a los responsables | [RT-378](../practicas/RT-378.md) · 40 min | [RA-113](../practicas/RA-113.md) · 20 min |
| Cruces | Detecta reservas que se pisan | [RT-386](../practicas/RT-386.md) · 40 min | [EN-036](../practicas/EN-036.md) · 20 min |
| Excel | Investiga el límite entre dos ensayos | [RT-387](../practicas/RT-387.md) · 40 min | [RA-115](../practicas/RA-115.md) · 20 min |
| Calidad | Evalúa un clasificador | [RT-394](../practicas/RT-394.md) · 40 min | [RA-118](../practicas/RA-118.md) · 20 min |
| Decisión | Comprueba si el contrato es viable | [RT-402](../practicas/RT-402.md) · 45 min | [RA-119](../practicas/RA-119.md) · 15 min |

## Ingeniería y arquitectura · 12 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-378 · Un mapa antes de mover una tabla](../practicas/RT-378.md) | Excel · Power Query y Azure | Guiada | 40 min |
| [RT-379 · El tablero que recibe el error por dos caminos](../practicas/RT-379.md) | Azure SQL Database o PostgreSQL | Independiente | 55 min |
| [RT-380 · Una flecha de vuelta rompe el cierre](../practicas/RT-380.md) | Python | Semiguiada | 50 min |
| [RT-381 · ¿Qué tarea merece cuatro minutos menos?](../practicas/RT-381.md) | Azure Data Factory | Exploratoria | 55 min |
| [RT-382 · Una prueba verde con un padre en rojo](../practicas/RT-382.md) | Azure SQL Database o PostgreSQL | Independiente | 55 min |
| [RT-383 · Recuperar un día sin volver a cargar dos semanas](../practicas/RT-383.md) | Azure Data Lake Storage Gen2 y Azure Data Factory | Semiguiada | 45 min |
| [RT-384 · Un céntimo multiplicado por toda la caja](../practicas/RT-384.md) | PySpark | Semiguiada | 50 min |
| [RT-385 · Ventas al día y margen del martes](../practicas/RT-385.md) | Azure SQL Database y Power BI | Exploratoria | 55 min |
| [MP-071 · El turno de guardia de Ámbar](../practicas/MP-071.md) | Azure Data Factory y Azure SQL Database | Independiente | 3–4 h |
| [MP-072 · Dos portadas para un mismo almacén](../practicas/MP-072.md) | Azure SQL Database y Power BI | Exploratoria | 3–5 h |
| [EN-035 · Explica un corte parcial sin jerga](../practicas/EN-035.md) | Entrevista · Azure | Independiente | 20 min |
| [SE-027 · Tres avisos antes de abrir el informe](../practicas/SE-027.md) | Azure Data Factory y Power BI | Exploratoria | 60 min |

## Práctica técnica · 21 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-386 · Dos bandas, una misma sala](../practicas/RT-386.md) | SQL Server o PostgreSQL | Semiguiada | 40 min |
| [RT-387 · La reserva que sobrevivió al cierre](../practicas/RT-387.md) | Excel · Power Query | Guiada | 40 min |
| [RT-388 · El contador que sube y baja](../practicas/RT-388.md) | Python | Independiente | 55 min |
| [RT-389 · El intervalo escondido dentro de otro](../practicas/RT-389.md) | SQL Server o PostgreSQL | Exploratoria | 60 min |
| [RT-390 · ¿Cabe una hora de ensayo?](../practicas/RT-390.md) | Python | Semiguiada | 45 min |
| [RT-391 · Cerrada, vacía u ocupada](../practicas/RT-391.md) | Power BI | Independiente | 50 min |
| [RT-392 · La última hora libre vale distinto](../practicas/RT-392.md) | Excel | Exploratoria | 55 min |
| [RT-393 · Dos formas de encontrar la hora punta](../practicas/RT-393.md) | SQL Server o PostgreSQL | Independiente | 60 min |
| [RT-394 · ¿Cuántos subtítulos correctos acabamos revisando?](../practicas/RT-394.md) | Python | Guiada | 40 min |
| [RT-395 · Decide antes de ver el segundo lote](../practicas/RT-395.md) | Python | Independiente | 55 min |
| [RT-396 · Un precio nuevo para cada revisión](../practicas/RT-396.md) | Excel | Independiente | 50 min |
| [RT-397 · El orden que ahorra dinero y deja pasar más errores](../practicas/RT-397.md) | Python | Exploratoria | 55 min |
| [RT-398 · Una perilla para el comité de edición](../practicas/RT-398.md) | Power BI | Semiguiada | 55 min |
| [RT-399 · El empate del último clip](../practicas/RT-399.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-400 · El mapa de calor que ocultó el volumen](../practicas/RT-400.md) | Power BI | Exploratoria | 50 min |
| [RT-401 · El cambio de idiomas explica solo una parte](../practicas/RT-401.md) | Python | Exploratoria | 60 min |
| [RT-402 · ¿Sobran plazas en el lote y faltan en el día?](../practicas/RT-402.md) | Excel | Independiente | 45 min |
| [MP-073 · Una agenda que explica sus conflictos](../practicas/MP-073.md) | SQL Server o PostgreSQL y Power BI | Independiente | 3–4 h |
| [MP-074 · Salvar el máximo de ensayos](../practicas/MP-074.md) | Python y Excel | Exploratoria | 3–4 h |
| [MP-075 · El presupuesto que caduca al llegar el siguiente lote](../practicas/MP-075.md) | Python | Independiente | 3–4 h |
| [MP-076 · El comité de calidad tiene diez minutos](../practicas/MP-076.md) | Excel y Power BI | Exploratoria | 3–4 h |

## Formación analítica · 18 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RA-113 · ¿A quién despiertas a medianoche?](../practicas/RA-113.md) | Criterio analítico | Independiente | 20 min |
| [RA-114 · ¿Qué quiere decir «al día»?](../practicas/RA-114.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-115 · La reserva que no merece una llamada](../practicas/RA-115.md) | Criterio analítico | Independiente | 20 min |
| [RA-116 · ¿Mayor pico o más minutos de conflicto?](../practicas/RA-116.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-117 · El dato que falta para prometer ingresos](../practicas/RA-117.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-118 · Una política que acierta sin revisar](../practicas/RA-118.md) | Criterio analítico | Independiente | 20 min |
| [RA-119 · La misma cola con un precio diferente](../practicas/RA-119.md) | Criterio analítico | Exploratoria | 15 min |
| [RA-120 · El secreto detrás de un inmejorable 100 %](../practicas/RA-120.md) | Criterio analítico | Exploratoria | 20 min |
| [CN-158 · El jugo que conviene poner a la entrada](../practicas/CN-158.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-159 · Descuentos que cruzan la línea](../practicas/CN-159.md) | Herramienta libre | Independiente | 55 min |
| [CN-160 · Un puesto de apoyo por día](../practicas/CN-160.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-161 · Un bono por llenar los silencios](../practicas/CN-161.md) | Herramienta libre | Semiguiada | 55 min |
| [CN-162 · No cierres la sala equivocada](../practicas/CN-162.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-163 · Una oferta para revisar cuarenta y tres más](../practicas/CN-163.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-164 · El contrato que exige un mínimo por idioma](../practicas/CN-164.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-165 · Carta al cliente después de la auditoría](../practicas/CN-165.md) | Herramienta libre | Exploratoria | 60 min |
| [EN-036 · Una consulta en la pizarra](../practicas/EN-036.md) | SQL Server o PostgreSQL · Entrevista | Independiente | 20 min |
| [EN-037 · Vende tu decisión al equipo contrario](../practicas/EN-037.md) | Entrevista · Análisis de negocio | Exploratoria | 20 min |

[Guía de práctica](EMPIEZA.md) · [Índice general](../README.md)
