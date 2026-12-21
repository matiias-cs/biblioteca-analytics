# Entrega 19 · Del dato sucio a la decisión

**70 prácticas ordenadas por prioridad** · 32 retos técnicos, 10 retos analíticos, 10 casos, 10 miniproyectos, 6 entrevistas y 2 simulaciones.

Un banco reenvía un archivo justo antes del cierre. ¿Qué pago contarías si hay dos importes para el mismo abono? Abre [RT-428 en Jupyter](../cuadernos/RT-428.ipynb) o [lee la ficha](../practicas/RT-428.md). En 45 minutos deberías poder presentar un registro de exclusiones. Reserva otros 15 para defenderlo en [EN-041](../practicas/EN-041.md).

Si ya tienes tu entorno listo, también puedes entrar por [SQL](../practicas/RT-429.md), [Excel](../practicas/RT-435.md) o [Power BI](../practicas/RT-431.md). Para SQL basta el grupo 19 de [PostgreSQL](../datos/carga_19_postgresql.sql) o [SQL Server y Azure SQL](../datos/carga_19_sqlserver.sql). Usa una base de práctica.

## Cómo aprovechar el bloque

Cada ficha presenta el negocio, las reglas y un ejemplo concreto antes del encargo. Toma una decisión por escrito antes de desplegar la pista. Al terminar, abre la solución. Compara el método, los números y la recomendación. Si difieren, busca la primera fila que explique la diferencia. Por ejemplo, en [la solución de RT-429](../soluciones/RT-429.md) podrás seguir el efecto de los pagos parciales sobre la cartera.

En `INICIO.html` abre **Ruta final**. Las 70 fichas tienen una pregunta de control. En 54 de ellas puedes comprobar también la tabla completa. La verificación numérica deja a tu cargo explicar los supuestos, las limitaciones y la decisión. Si quieres practicar sin ayuda, activa **Sin pistas**.

| Negocio simulado | Decisión | Qué conviene comprobar |
|---|---|---|
| Dársena · distribución | A quién cobrar y qué saldo publicar | ¿Una corrección o una unión cambió el importe? |
| Cobalto · suscripciones | Qué cuentas retener y dónde invertir | ¿Todos los clientes tuvieron la misma oportunidad de llegar al mes evaluado? |
| Bambú · cocina | Cuánto preparar y dónde probar un cambio | ¿El ahorro compensa el costo y protege el nivel de servicio? |

Las fichas son independientes. El orden prioriza las habilidades que más se reutilizan. Elige una etapa según el tiempo disponible y, dentro de ella, los temas que necesitas reforzar.

## Prioridad 1 · 12 esenciales

Empieza aquí si solo tienes tiempo para una parte. Practica limpieza, uniones, modelos, medidas, cohortes y control de cargas. Antes de avanzar, comprueba que puedes explicar qué representa cada fila, reproducir una cifra por dos caminos y recomendar una acción.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-428 · El abono que volvió tres veces](../practicas/RT-428.md) | Python | Semiguiada | 45 min |
| [RT-429 · La cartera que Finanzas no reconoce](../practicas/RT-429.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-430 · Las cinco bandejas de cobranza](../practicas/RT-430.md) | Excel · Power Query | Guiada | 45 min |
| [RT-431 · El saldo que cambia al mover una fecha](../practicas/RT-431.md) | Power BI | Semiguiada | 60 min |
| [RT-432 · Explica el cambio de ingresos sin perder las bajas](../practicas/RT-432.md) | SQL Server o PostgreSQL | Semiguiada | 60 min |
| [RT-433 · ¿Siguieron pagando o simplemente volvieron?](../practicas/RT-433.md) | Python | Independiente | 50 min |
| [RT-434 · Retener ingresos sin contar clientes nuevos](../practicas/RT-434.md) | Power BI | Independiente | 55 min |
| [RT-435 · La cocina con más ventas no gana más](../practicas/RT-435.md) | Excel | Guiada | 45 min |
| [RT-436 · ¿Se puede servir lo que hoy se desecha?](../practicas/RT-436.md) | Python | Exploratoria | 45 min |
| [RT-437 · La tercera página se cayó a mitad de carga](../practicas/RT-437.md) | Azure Data Factory y Azure SQL | Semiguiada | 45 min |
| [RA-129 · La alarma que parece más útil de lo que es](../practicas/RA-129.md) | Criterio analítico | Exploratoria | 15 min |
| [CN-174 · Un solo plato para el piloto de ahorro](../practicas/CN-174.md) | Herramienta libre | Exploratoria | 45 min |

## Prioridad 2 · 28 para consolidar

Pasa de obtener una cifra a hacerla reproducible. Trabaja con índices, una API, medidas que responden a filtros, matrices dinámicas y automatización. Conserva una comparación de rendimiento con los mismos datos y una prueba de fallo. Los miniproyectos MP-083, MP-086 y MP-091 permiten cerrar un negocio a la vez.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-438 · Cuatro socios desaparecen de la lista](../practicas/RT-438.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-439 · La misma cartera con menos lecturas](../practicas/RT-439.md) | SQL Server o PostgreSQL | Independiente | 55 min |
| [RT-440 · El cursor vuelve a entregar una página](../practicas/RT-440.md) | Python · API REST | Semiguiada | 60 min |
| [RT-442 · Tres llamadas por zona](../practicas/RT-442.md) | Power BI | Independiente | 50 min |
| [RA-130 · ¿Pagada o pendiente?](../practicas/RA-130.md) | Criterio analítico | Independiente | 15 min |
| [RA-131 · Bloquear una llamada no elimina una deuda](../practicas/RA-131.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-132 · Dos maneras de ordenar las zonas](../practicas/RA-132.md) | Criterio analítico | Exploratoria | 25 min |
| [CN-175 · Ocho llamadas antes del cierre](../practicas/CN-175.md) | Herramienta libre | Exploratoria | 40 min |
| [CN-176 · Una promesa de caja para los próximos veinte días](../practicas/CN-176.md) | Herramienta libre | Exploratoria | 40 min |
| [MP-083 · Un cierre que se puede defender ante Finanzas](../practicas/MP-083.md) | SQL y Power BI | Exploratoria | 3–4 h |
| [RT-443 · Una cancelación que duró siete meses](../practicas/RT-443.md) | SQL Server o PostgreSQL | Independiente | 50 min |
| [RT-444 · Cuánto tarda en volver la inversión](../practicas/RT-444.md) | Python | Semiguiada | 50 min |
| [RT-445 · El cero que inventó una baja](../practicas/RT-445.md) | Excel · Power Query | Semiguiada | 45 min |
| [RT-446 · Siete invitaciones a capacitación](../practicas/RT-446.md) | Excel | Independiente | 40 min |
| [RT-448 · Una alerta construida con información de mañana](../practicas/RT-448.md) | SQL Server o PostgreSQL | Independiente | 50 min |
| [RT-449 · Una tarjeta para tres preguntas](../practicas/RT-449.md) | Power BI | Exploratoria | 55 min |
| [RA-133 · El ingreso medio depende de quién cuenta](../practicas/RA-133.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-134 · Una vuelta no es una adquisición](../practicas/RA-134.md) | Criterio analítico | Exploratoria | 20 min |
| [CN-178 · Un presupuesto para captar cuentas nuevas](../practicas/CN-178.md) | Herramienta libre | Exploratoria | 50 min |
| [MP-086 · Una cascada para entender el crecimiento](../practicas/MP-086.md) | SQL y Power BI | Exploratoria | 3–4 h |
| [RT-450 · La peor semana no empezó un lunes](../practicas/RT-450.md) | SQL Server o PostgreSQL | Independiente | 50 min |
| [RT-451 · El pronóstico que se copiaba la respuesta](../practicas/RT-451.md) | Python | Independiente | 60 min |
| [RT-452 · Un horno averiado y 65 raciones](../practicas/RT-452.md) | Excel | Exploratoria | 50 min |
| [RT-453 · Servir un pedido no garantiza conservar la venta](../practicas/RT-453.md) | Power BI | Semiguiada | 45 min |
| [RT-457 · El botón que confirma antes de publicar](../practicas/RT-457.md) | Excel · VBA | Independiente | 60 min |
| [RA-136 · La promoción perdió por goleada en el total](../practicas/RA-136.md) | Criterio analítico | Exploratoria | 15 min |
| [RA-137 · Sobró comida y hubo clientes sin plato](../practicas/RA-137.md) | Criterio analítico | Exploratoria | 15 min |
| [MP-091 · El reporte que se genera antes de abrir](../practicas/MP-091.md) | Python y Excel | Independiente | 2–3 h |

## Prioridad 3 · 30 para profundizar y cerrar

Elige según tus intereses. Para ingeniería comienza por el [laboratorio de Dársena](../azure/19/README.md). Para análisis, practica incertidumbre y validación temporal. En las dos simulaciones registra tu decisión al final de cada ronda. Deja [MP-092](../practicas/MP-092.md) para el final. Tendrás cinco minutos para defender ante Operaciones dónde invertir primero.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-441 · Dos procesos reclaman el mismo lote](../practicas/RT-441.md) | Azure SQL Database o PostgreSQL | Exploratoria | 60 min |
| [RT-458 · Un contrato para publicar meses completos](../practicas/RT-458.md) | Azure Data Factory y Azure SQL | Exploratoria | 50 min |
| [RT-459 · El extracto que revela demasiado](../practicas/RT-459.md) | Azure SQL Database o PostgreSQL | Exploratoria | 55 min |
| [RT-455 · Del CSV al resumen semanal en Spark](../practicas/RT-455.md) | PySpark · Parquet | Semiguiada | 60 min |
| [RT-456 · Cuando el tablero deja de emitir alertas](../practicas/RT-456.md) | Azure Data Factory y Azure SQL | Independiente | 45 min |
| [RT-447 · ¿Cuánta incertidumbre tiene el margen medio?](../practicas/RT-447.md) | Python y estadística | Semiguiada | 55 min |
| [RT-454 · Promociones en días que ya eran fuertes](../practicas/RT-454.md) | Python y estadística | Exploratoria | 60 min |
| [RA-135 · ¿Qué canal resiste un aumento de costos?](../practicas/RA-135.md) | Criterio analítico | Independiente | 20 min |
| [RA-138 · Devoluciones caras y devoluciones frecuentes](../practicas/RA-138.md) | Criterio analítico | Independiente | 20 min |
| [CN-177 · Un límite de crédito difícil de recuperar](../practicas/CN-177.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-179 · El descuento por plazas vacías](../practicas/CN-179.md) | Herramienta libre | Exploratoria | 40 min |
| [CN-180 · ¿A qué canal asignar un taller de soporte?](../practicas/CN-180.md) | Herramienta libre | Exploratoria | 35 min |
| [CN-181 · La ruta de recuperación de sobrantes](../practicas/CN-181.md) | Herramienta libre | Exploratoria | 35 min |
| [CN-182 · Cerrar los fines de semana](../practicas/CN-182.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-183 · El nuevo precio del proveedor](../practicas/CN-183.md) | Herramienta libre | Exploratoria | 40 min |
| [MP-084 · Del extracto bancario a una carga recuperable](../practicas/MP-084.md) | Python y Azure Data Factory | Independiente | 3–4 h |
| [MP-085 · El puente de caja de fin de mes](../practicas/MP-085.md) | Excel · Power Query | Independiente | 2–3 h |
| [MP-087 · Retención con una población comparable](../practicas/MP-087.md) | Python | Exploratoria | 2–3 h |
| [MP-088 · El almacén de altas, bajas y regresos](../practicas/MP-088.md) | Azure SQL Database o PostgreSQL | Independiente | 3–4 h |
| [MP-089 · ¿Dónde se pierde el margen de cocina?](../practicas/MP-089.md) | Power BI | Exploratoria | 3–4 h |
| [MP-090 · Un pronóstico que sí se puede costear](../practicas/MP-090.md) | Python | Exploratoria | 2–3 h |
| [EN-041 · El abono que DISTINCT no sabe corregir](../practicas/EN-041.md) | Defensa oral | Independiente | 15 min |
| [EN-042 · Un JOIN que aprueba todos los conteos de clientes](../practicas/EN-042.md) | Defensa oral | Independiente | 15 min |
| [EN-043 · El CAC que reaparece en cada mes](../practicas/EN-043.md) | Defensa oral | Independiente | 15 min |
| [EN-044 · ¿Cuál es la tasa de bajas correcta?](../practicas/EN-044.md) | Defensa oral | Exploratoria | 15 min |
| [EN-045 · ¿En qué tabla guardarías el alquiler?](../practicas/EN-045.md) | Defensa oral | Independiente | 15 min |
| [EN-046 · Una respuesta para quien solo pide vender más](../practicas/EN-046.md) | Defensa oral | Exploratoria | 15 min |
| [SE-029 · Guardia de cierre con una cifra en disputa](../practicas/SE-029.md) | SQL y comunicación | Exploratoria | 60 min |
| [SE-030 · El comité donde tienes que defender tu propio piloto](../practicas/SE-030.md) | Análisis y comunicación | Exploratoria | 60 min |
| [MP-092 · Tu defensa final ante Operaciones](../practicas/MP-092.md) | SQL y Power BI | Exploratoria | 4–5 h |

## Seis sesiones de una hora

Son combinaciones de las fichas anteriores. Preparar el entorno queda fuera de la hora.

| Tema | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| Cobranza | Limpia y explica tus exclusiones | [RT-428](../practicas/RT-428.md) · 45 min | [EN-041](../practicas/EN-041.md) · 15 min |
| SQL | Defiende el grano de tu consulta | [RT-429](../practicas/RT-429.md) · 45 min | [EN-042](../practicas/EN-042.md) · 15 min |
| Cartera | Distingue el saldo parcial | [RT-430](../practicas/RT-430.md) · 45 min | [RA-130](../practicas/RA-130.md) · 15 min |
| Clientes | Compara el costo y la retención | [RT-446](../practicas/RT-446.md) · 40 min | [RA-133](../practicas/RA-133.md) · 20 min |
| Cocina | Reconcilia producción y pedidos | [RT-435](../practicas/RT-435.md) · 45 min | [RA-137](../practicas/RA-137.md) · 15 min |
| Servicio | Defiende una intervención | [RT-453](../practicas/RT-453.md) · 45 min | [EN-046](../practicas/EN-046.md) · 15 min |

## ¿Cuándo dar una práctica por terminada?

- **Exactitud.** Puedes reproducir el cálculo desde la fuente y contrastar un caso límite.
- **Rendimiento.** En las tareas técnicas comparas resultados antes de medir tiempos o lecturas. Conservas el volumen y las condiciones de prueba.
- **Criterio.** Explicas en un minuto qué conviene hacer, qué evidencia lo respalda y con qué dato cambiarías de opinión.

Si necesitas reforzar algo, repite la ficha con una fecha distinta, una fila duplicada o un límite de capacidad más bajo. Si ya puedes defender tus decisiones, escoge una de las [diez propuestas de CV](../proyectos-cv/README.md) y documenta tu propia solución.

[Guía de práctica](EMPIEZA.md) · [Mapa de la biblioteca](RUTA.md) · [Índice general](../README.md)
