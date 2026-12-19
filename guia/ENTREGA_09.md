# Entrega 09 · ¿En qué momento cambió la cifra?

**50 actividades nuevas** · 24 retos técnicos · 7 ejercicios de razonamiento · 11 casos de estudio · 4 miniproyectos · 2 entrevistas · 2 simulaciones

[Fundamentos de ingeniería y arquitectura](INGENIERIA_Y_ARQUITECTURA.md) · [Formación analítica](CASOS.md) · [Comparar rendimiento](RENDIMIENTO.md) · [Conservar mi progreso](EMPIEZA.md)

En el festival **Acorde**, sigue ocho soles desde una compra hasta un tablero. En la lavandería **Espuma**, reconstruye tickets corregidos y asigna las zonas vigentes. En las salas de escape de **Candado**, comprueba si una pista gratis hace que los grupos regresen.

**Para empezar** abre `INICIO.html` con un navegador y elige **Entrega 09**. Los tres botones de ruta separan el contenido de esta entrega. En la primera ruta puedes leer la guía de fundamentos antes de elegir un reto. Las fichas son independientes y sus tiempos no incluyen instalaciones.

Los datos de Espuma y Candado están en [el grupo 09](../datos/README.md). Si trabajas en SQL, elige [PostgreSQL](../datos/carga_09_postgresql.sql) o [SQL Server](../datos/carga_09_sqlserver.sql). Acorde reutiliza los archivos del grupo 06. No recargues tablas existentes. Los tres casos públicos incluyen CSV y fuentes.

## Cinco sesiones de una hora

| Área | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| Ingeniería | Compara ETL y ELT y rastrea una compra | [RT-185](../practicas/RT-185.md) · 40 min | [RT-187](../practicas/RT-187.md) · 20 min |
| Arquitectura | Valida la entrada y defiende un diseño simple | [RT-184](../practicas/RT-184.md) · 40 min | [EN-017](../practicas/EN-017.md) · 20 min |
| SQL | Comprueba el denominador y explica la unidad | [RT-194](../practicas/RT-194.md) · 40 min | [RA-055](../practicas/RA-055.md) · 20 min |
| Excel | Compara ventanas y protege el objetivo inicial | [RT-195](../practicas/RT-195.md) · 40 min | [RA-059](../practicas/RA-059.md) · 20 min |
| Criterio analítico | Contrasta semanas y explica el resultado | [CN-084](../practicas/CN-084.md) · 40 min | [EN-018](../practicas/EN-018.md) · 20 min |

## Fundamentos de ingeniería y arquitectura · 14

Rastrea una venta, controla copias y reconstruye la zona correcta. Las primeras seis fichas usan Acorde y el resto, Espuma. [Abre la guía de conceptos](INGENIERIA_Y_ARQUITECTURA.md).

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-184 · El lote que aprobó el conteo](../practicas/RT-184.md) | Python | Guiada | 40 min |
| [RT-185 · ¿Transformar antes o después de cargar?](../practicas/RT-185.md) | Python y SQL | Semiguiada | 40 min |
| [RT-187 · Sigue los ocho soles](../practicas/RT-187.md) | Herramienta libre | Independiente | 20 min |
| [RT-186 · Tres destinos para un mismo festival](../practicas/RT-186.md) | Python | Semiguiada | 45 min |
| [EN-017 · ¿Un lago para dos archivos?](../practicas/EN-017.md) | Comunicación técnica | Exploratoria | 20 min |
| [MP-032 · El tablero que se corrige sin rehacer el festival](../practicas/MP-032.md) | Python y Azure Data Factory | Independiente | 2–3 h |
| [RT-188 · Una copia no es una actualización](../practicas/RT-188.md) | SQL Server o PostgreSQL | Guiada | 40 min |
| [RT-189 · La secadora vuelve a empezar](../practicas/RT-189.md) | Python | Semiguiada | 55 min |
| [RT-190 · La zona del día del lavado](../practicas/RT-190.md) | SQL Server o PostgreSQL | Semiguiada | 50 min |
| [RT-191 · Un modelo que cabe en una servilleta](../practicas/RT-191.md) | Power BI | Independiente | 50 min |
| [RT-192 · Treinta días que esconden dos errores](../practicas/RT-192.md) | Excel y Power Query | Exploratoria | 40 min |
| [RT-193 · Del registro crudo al resumen diario](../practicas/RT-193.md) | PySpark o SQL | Semiguiada | 60 min |
| [MP-033 · Tu primer almacén de datos de lavandería](../practicas/MP-033.md) | SQL y Python | Semiguiada | 3–4 h |
| [SE-016 · El lote conflictivo de las ocho](../practicas/SE-016.md) | SQL o Python | Independiente | 60 min |

## Práctica técnica · 16

Resuelve el cálculo con SQL, Python, Excel, Power BI, PySpark o estadística. Comprueba el resultado antes de medir el rendimiento.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-194 · El LEFT JOIN que perdió a los ausentes](../practicas/RT-194.md) | SQL Server o PostgreSQL | Semiguiada | 40 min |
| [RT-195 · Un selector que cambia la historia](../practicas/RT-195.md) | Excel | Semiguiada | 40 min |
| [RT-196 · La pista cuesta aunque nadie la pida](../practicas/RT-196.md) | Power BI | Independiente | 45 min |
| [RT-197 · Leer todo, elegir columnas o leer por bloques](../practicas/RT-197.md) | Python | Exploratoria | 45 min |
| [RT-198 · Nueve lugares en el cuadro de honor](../practicas/RT-198.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-199 · Cuando una venta deja menos que cero](../practicas/RT-199.md) | Excel y Power Query | Semiguiada | 45 min |
| [RT-200 · Dos mapas para la misma red](../practicas/RT-200.md) | Power BI | Exploratoria | 50 min |
| [RT-201 · ¿Qué podría pasar solo por el sorteo?](../practicas/RT-201.md) | Python y estadística | Guiada | 60 min |
| [RT-202 · El puente entre dos cierres](../practicas/RT-202.md) | Python | Independiente | 50 min |
| [RT-203 · La carrera hasta el primer regreso](../practicas/RT-203.md) | SQL Server o PostgreSQL | Semiguiada | 45 min |
| [RT-204 · Regatear el precio de la pista](../practicas/RT-204.md) | Excel | Independiente | 45 min |
| [MP-034 · El tablero que podría jubilar una pista](../practicas/MP-034.md) | Power BI y Excel | Exploratoria | 2–3 h |
| [RT-205 · El dinero que viajó antes de salir](../practicas/RT-205.md) | Power BI | Semiguiada | 40 min |
| [RT-206 · Dos listas que nunca se cruzan](../practicas/RT-206.md) | PySpark o SQL | Independiente | 50 min |
| [RT-207 · ¿Cuántos locales tienes que visitar?](../practicas/RT-207.md) | Excel | Exploratoria | 40 min |
| [MP-035 · Una auditoría con dos paradas](../practicas/MP-035.md) | Python y Excel | Independiente | 2–3 h |

## Formación analítica · 20

Define métricas, cuestiona supuestos y presenta decisiones. Los tres casos públicos reutilizan los extractos de la entrega 08 con escenarios nuevos.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RA-055 · ¿Quién volvió exactamente?](../practicas/RA-055.md) | Razonamiento | Semiguiada | 20 min |
| [RA-059 · Siete días para elegir una cifra](../practicas/RA-059.md) | Razonamiento | Independiente | 20 min |
| [CN-076 · Una temporada con menos visitantes extranjeros](../practicas/CN-076.md) | Herramienta libre | Semiguiada | 35 min |
| [RA-056 · Una buena señal y dos conclusiones](../practicas/RA-056.md) | Razonamiento | Independiente | 20 min |
| [CN-083 · La pista gratis y los minutos imposibles](../practicas/CN-083.md) | Herramienta libre | Exploratoria | 45 min |
| [RA-058 · El canal más valioso depende de la pregunta](../practicas/RA-058.md) | Razonamiento | Exploratoria | 25 min |
| [CN-080 · ¿Se paga la nueva comisión de la app?](../practicas/CN-080.md) | Herramienta libre | Semiguiada | 35 min |
| [CN-079 · Un premio por territorios](../practicas/CN-079.md) | Herramienta libre | Independiente | 40 min |
| [RA-060 · Las dos versiones de una buena tienda](../practicas/RA-060.md) | Razonamiento | Exploratoria | 20 min |
| [RA-061 · La pista que algunos prefirieron ignorar](../practicas/RA-061.md) | Razonamiento | Exploratoria | 25 min |
| [CN-077 · La frontera del presupuesto de distribución](../practicas/CN-077.md) | Herramienta libre | Independiente | 40 min |
| [CN-084 · La propuesta que solo funciona en la cuarta semana](../practicas/CN-084.md) | Herramienta libre | Independiente | 40 min |
| [EN-018 · Tres números y una repregunta](../practicas/EN-018.md) | Comunicación analítica | Exploratoria | 20 min |
| [CN-086 · El piloto de Faro pide otra oportunidad](../practicas/CN-086.md) | Herramienta libre | Exploratoria | 45 min |
| [RA-057 · Un reembolso que esconde una compra](../practicas/RA-057.md) | Razonamiento | Guiada | 20 min |
| [CN-081 · Contar devoluciones o recuperar dinero](../practicas/CN-081.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-082 · El puesto que cierra una hora antes](../practicas/CN-082.md) | Herramienta libre | Independiente | 40 min |
| [CN-085 · Los saldos que no se pueden vender dos veces](../practicas/CN-085.md) | Herramienta libre | Semiguiada | 45 min |
| [CN-078 · El margen que resistiría una caída de Servicios](../practicas/CN-078.md) | Herramienta libre | Exploratoria | 45 min |
| [SE-017 · Comité de renovación en una hora](../practicas/SE-017.md) | Herramienta libre | Independiente | 60 min |

## Cómo contrastar tu trabajo

Hay 32 comparaciones de tablas CSV y 48 controles numéricos en esta entrega. Las entrevistas se revisan con la respuesta orientativa. En las simulaciones abre las rondas en orden. El modo **Sin pistas** permite intentar cualquier ficha sin ver los controles.

En los scripts de pandas los mensajes de diagnóstico se separan de la salida CSV. En RT-185 puedes contrastar una exportación SQL pasando su ruta al programa con `python soluciones/codigo/RT-185.py mi_resumen.csv`. Las referencias de Spark muestran los planes antes del resultado. Copia a tu CSV solo la tabla con su encabezado.

Las propuestas de nube son opcionales. El CDC de la lavandería es un registro simulado y las referencias de PySpark usan una sesión local. Los archivos de Excel y Power BI los construyes tú con ayuda de las instrucciones y las cifras de control.

[Entrega 08](ENTREGA_08.md) · [Índice](../README.md)
