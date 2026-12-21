# Entrega 18 · Una factura sospechosa y un cupón en duda

**51 actividades nuevas** · 888 de 1 040 en la biblioteca · 152 pendientes

En **Ronda**, un envío de envases puede llegar en varias partes. El tablero muestra un aumento de gastos justo cuando se incorpora ese detalle. En **Trazo**, una imprenta regala cupones para vender más álbumes. Marketing quiere repetir la campaña y Finanzas pregunta cuánto dinero dejó realmente.

## Elige una primera práctica

| Si quieres practicar… | Abre primero | Después de intentarlo |
|---|---|---|
| SQL · Explicar una factura antes de aprobarla | [RT-403 · Los fletes de Ronda](../practicas/RT-403.md) | [Reconstruye el error con un viaje](../soluciones/RT-403.md) |
| Excel · Decidir qué contar como comprador | [RT-417 · La tasa de compra](../practicas/RT-417.md) | [Compara fórmulas, tabla y conclusión](../soluciones/RT-417.md) |
| Python · Reconstruir un informe histórico | [RT-404 · Cuaderno de Jupyter](../cuadernos/RT-404.ipynb) | [Verifica el corte y los recibos posteriores](../soluciones/RT-404.md) |
| Criterio propio · Elegir a quién ayudar primero | [RA-123 · Una sola furgoneta](../practicas/RA-123.md) | [Contrasta dos prioridades defendibles](../soluciones/RA-123.md) |

Lee primero quién necesita la respuesta y qué decisión está en juego. Usa el ejemplo para interpretar los campos. Antes de abrir la pista, escribe qué representa una fila y qué dato podría hacerte cambiar de opinión.

Resuelve el encargo y guarda tu resultado. Las 51 fichas tienen una comprobación numérica y 40 admiten una tabla CSV adicional en `INICIO.html`. Al abrir la solución verás el razonamiento, las cifras, una prueba para detectar errores y un ejemplo de comunicación. En las actividades abiertas puedes defender otra decisión si respeta las restricciones y la respaldas con evidencia.

## Prepara los datos

- **Sin conexión.** Extrae la biblioteca completa y abre `INICIO.html`. Elige **Entrega 18**. Puedes guardar tus notas, verificar cifras y desplegar la solución en la misma pantalla.
- **SQL.** En una base de práctica ejecuta una sola carga del grupo 18. Elige [PostgreSQL](../datos/carga_18_postgresql.sql) o [SQL Server y Azure SQL](../datos/carga_18_sqlserver.sql). Las tablas llevan el prefijo `lab_`.
- **Jupyter.** Los [diez cuadernos nuevos](../cuadernos/README.md) leen los archivos originales y reservan espacio para tu trabajo. La solución se despliega al final. RT-408 usa PySpark y requiere Java.
- **Excel y Power BI.** Importa las tablas enlazadas en la ficha. Revisa el [diccionario](../datos/README.md) antes de relacionarlas. Los importes se almacenan en céntimos.
- **Azure.** El [laboratorio de Ronda](../azure/18/README.md) incluye una simulación local en Python y una propuesta de implementación en Azure. Prueba qué se publica si una semana llega dos veces.

## Cinco sesiones de una hora

| Tema | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| Fletes | Comprueba una unión y defiende la carga | [RT-403](../practicas/RT-403.md) · 40 min | [EN-038](../practicas/EN-038.md) · 20 min |
| Lago de datos | Distingue fechas de operación | [RT-406](../practicas/RT-406.md) · 40 min | [RA-122](../practicas/RA-122.md) · 20 min |
| Conversión | Construye y explica el denominador | [RT-417](../practicas/RT-417.md) · 40 min | [EN-039](../practicas/EN-039.md) · 20 min |
| Operación | Compara dos reglas de reparto | [RT-415](../practicas/RT-415.md) · 45 min | [RA-123](../practicas/RA-123.md) · 15 min |
| Negociación | Determina una tarifa viable | [RT-425](../practicas/RT-425.md) · 45 min | [EN-040](../practicas/EN-040.md) · 15 min |

## Ingeniería y arquitectura · 12 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-403 · ¿Por qué subió el flete sin salir otro camión?](../practicas/RT-403.md) | SQL Server o PostgreSQL | Semiguiada | 40 min |
| [RT-404 · El informe del viernes que cambió el lunes](../practicas/RT-404.md) | Python | Independiente | 50 min |
| [RT-405 · La sucursal que desapareció del inventario](../practicas/RT-405.md) | SQL Server o PostgreSQL | Independiente | 55 min |
| [RT-406 · Particiones que cuentan historias distintas](../practicas/RT-406.md) | Azure Data Lake Storage Gen2 | Guiada | 40 min |
| [RT-407 · El reintento que duplicó la segunda semana](../practicas/RT-407.md) | Azure Data Factory | Exploratoria | 50 min |
| [RT-408 · ¿Conviene mover la tabla grande?](../practicas/RT-408.md) | PySpark | Semiguiada | 50 min |
| [RT-409 · Un recibo repetido y otro imposible](../practicas/RT-409.md) | Azure SQL Database o PostgreSQL | Independiente | 55 min |
| [RT-410 · Cuando la red cuadra y las bases no](../practicas/RT-410.md) | Azure SQL Database y Power BI | Exploratoria | 55 min |
| [MP-077 · Un inventario que se puede reconstruir](../practicas/MP-077.md) | Azure Data Lake Storage, Data Factory y Azure SQL | Independiente | 3–4 h |
| [MP-078 · El almacén que separa flujos y saldos](../practicas/MP-078.md) | Azure SQL Database y Power BI | Exploratoria | 4–5 h |
| [EN-038 · Defiende una carga que se puede repetir](../practicas/EN-038.md) | Azure Data Factory · Entrevista | Independiente | 20 min |
| [SE-028 · El comité se reúne en una hora](../practicas/SE-028.md) | Azure Data Factory y Power BI | Exploratoria | 60 min |

## Práctica técnica · 21 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-411 · Dos archivos, un libro de movimientos](../practicas/RT-411.md) | Excel · Power Query | Guiada | 45 min |
| [RT-412 · La tarjeta que sumó tres semanas de inventario](../practicas/RT-412.md) | Power BI | Independiente | 55 min |
| [RT-413 · Las alertas que volvieron sin avisar](../practicas/RT-413.md) | SQL Server o PostgreSQL | Exploratoria | 60 min |
| [RT-414 · El costo de dormir en carretera](../practicas/RT-414.md) | Python | Exploratoria | 55 min |
| [RT-415 · ¿Cuánto habría que mover esta noche?](../practicas/RT-415.md) | Excel | Independiente | 45 min |
| [RT-416 · La promesa de dos días](../practicas/RT-416.md) | Python | Independiente | 50 min |
| [RT-417 · ¿Quién entra en la tasa de compra?](../practicas/RT-417.md) | Excel | Guiada | 40 min |
| [RT-418 · El mensaje que se cobró por cada pedido](../practicas/RT-418.md) | SQL Server o PostgreSQL | Independiente | 50 min |
| [RT-419 · Del envío al canje, sin perder personas](../practicas/RT-419.md) | Python | Semiguiada | 45 min |
| [RT-420 · La barra que llegaba siempre al cien por ciento](../practicas/RT-420.md) | Power BI | Independiente | 50 min |
| [RT-421 · La segunda compra que parecía una captación](../practicas/RT-421.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-422 · ¿Y si el sorteo hubiera salido distinto?](../practicas/RT-422.md) | Python | Semiguiada | 60 min |
| [RT-423 · Un resultado positivo con margen de duda](../practicas/RT-423.md) | Python | Exploratoria | 60 min |
| [RT-424 · El total que esconde un canal en rojo](../practicas/RT-424.md) | Power BI | Exploratoria | 55 min |
| [RT-425 · El precio máximo de un mensaje](../practicas/RT-425.md) | Excel | Independiente | 45 min |
| [RT-426 · Elige canales con un presupuesto cerrado](../practicas/RT-426.md) | Python | Exploratoria | 55 min |
| [RT-427 · ¿Qué cambia si cortamos la campaña a los siete días?](../practicas/RT-427.md) | SQL Server o PostgreSQL | Independiente | 50 min |
| [MP-079 · Rediseña las reservas mínimas](../practicas/MP-079.md) | Python y Excel | Exploratoria | 3–4 h |
| [MP-080 · La mesa de control del viernes](../practicas/MP-080.md) | Excel · Power Query | Independiente | 2–3 h |
| [MP-081 · El ensayo que resiste una segunda lectura](../practicas/MP-081.md) | Python | Exploratoria | 3–4 h |
| [MP-082 · Defiende un presupuesto con el tablero abierto](../practicas/MP-082.md) | Power BI y Excel | Exploratoria | 3–4 h |

## Formación analítica · 18 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RA-121 · ¿Faltan envases o falta esperar?](../practicas/RA-121.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-122 · Dos viernes sin despachos](../practicas/RA-122.md) | Criterio analítico | Independiente | 20 min |
| [RA-123 · Dos maneras de priorizar la misma furgoneta](../practicas/RA-123.md) | Criterio analítico | Exploratoria | 15 min |
| [RA-124 · ¿Una diferencia absoluta equivale a pérdidas?](../practicas/RA-124.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-125 · ¿Recibir el mensaje o ser asignado?](../practicas/RA-125.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-126 · ¿Se duplicó la conversión?](../practicas/RA-126.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-127 · El descuento que aparece dos veces](../practicas/RA-127.md) | Criterio analítico | Exploratoria | 20 min |
| [RA-128 · El canal con más repetidores](../practicas/RA-128.md) | Criterio analítico | Exploratoria | 20 min |
| [CN-166 · La factura que se revisa el martes](../practicas/CN-166.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-167 · Se busca una base para ayudar a San Miguel](../practicas/CN-167.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-168 · ¿Tenemos que comprar más envases?](../practicas/CN-168.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-169 · Una auditoría con tiempo para dos bases](../practicas/CN-169.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-170 · Dos metas para el próximo lanzamiento](../practicas/CN-170.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-171 · ¿Bajamos el cupón o renegociamos el contacto?](../practicas/CN-171.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-172 · Los clientes invisibles en el tablero de rentabilidad](../practicas/CN-172.md) | Herramienta libre | Exploratoria | 55 min |
| [CN-173 · Un correo al director que quiere escalar mañana](../practicas/CN-173.md) | Herramienta libre | Exploratoria | 60 min |
| [EN-039 · Treinta segundos para corregir el denominador](../practicas/EN-039.md) | SQL · Entrevista | Exploratoria | 20 min |
| [EN-040 · Cuando el gerente pide una respuesta binaria](../practicas/EN-040.md) | Comunicación ejecutiva | Exploratoria | 15 min |

[Guía de práctica](EMPIEZA.md) · [Índice general](../README.md)
