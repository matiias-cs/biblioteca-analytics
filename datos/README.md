# Diccionario de datos

Los 46 negocios simulados tienen 178 477 filas en 132 tablas. Los 22 casos con cifras públicas usan 13 extractos con 36 filas de datos históricos en archivos aparte, en `datos/publicos`. Sus preguntas son ficticias. Los CSV simulados están organizados en diecinueve grupos y usan coma como separador, UTF-8, fechas AAAA-MM-DD e importes enteros en soles o en céntimos según el diccionario de cada negocio. Cada caso es independiente. No unas clientes, artículos ni canales de empresas diferentes por coincidencia de nombres.

Los primeros ocho CSV están en `datos/csv`. El primer bloque operativo cubre de enero a marzo de 2026. Los seis CSV de Nébula, Pedal y Vector están en `datos/csv_02` y cubren períodos entre abril y mayo. Los seis CSV de Lumen, Andén y Forja están en `datos/csv_03`. Incluyen cierres entre junio y septiembre y recepciones posteriores en octubre para practicar cortes históricos. En `datos/csv_04` están los siete CSV de Mirador, Chispa y Nexo. Estos casos analizan noviembre de 2026. Hay estancias que cruzan los límites del mes. El experimento de Tinta se entrega como un corte independiente con siete días completos por usuario. En `datos/csv_05` están las cuatro tablas de Senda y Lumbre con observaciones entre septiembre y noviembre de 2026. En `datos/csv_06` se encuentran los cinco CSV de Acorde y Órbita. Usan minutos desde la apertura y semanas numeradas, respectivamente. En `datos/csv_07` están los seis CSV de Voltio y Lomo Azul, con días y semanas numerados. En `datos/csv_08` hay cinco CSV de Brinco y Prisma. El día se numera de forma independiente en cada negocio. En `datos/csv_09` están las cinco tablas de Espuma y Candado. El grupo 06 ya incluye los datos del festival Acorde. En `datos/csv_10` hay siete CSV de Pórtico y Brote. En Pórtico la unidad monetaria cambia de una versión a otra. En `datos/csv_11` hay cinco tablas de Relevo y tres de Trama. Los archivos del laboratorio de Azure son copias por semana de devoluciones ya incluidas. En `datos/csv_12` hay cuatro tablas de Solana y tres de EcoVoz. Para Solana, el directorio de Azure de la entrega 12 contiene particiones del mismo registro. En `datos/csv_13` hay cinco tablas de Muelle y tres de Torno. Los archivos diarios de `azure/13/entrada` repiten un subconjunto para ensayar el flujo. En `datos/csv_14` hay cuatro tablas de Butaca y cinco de Estela. Las particiones en `azure/14/entrada` contienen los mismos movimientos de Butaca agrupados por semana de carga. En `datos/csv_15` hay cuatro tablas de Racimo y tres de Pista. Los archivos JSONL de `azure/15/entrada` contienen la misma información de envíos y bandejas en formato anidado. En Racimo conserva `lectura` como texto con punto decimal. En `datos/csv_16` hay ocho tablas de Repara. La API reproduce el historial de capturas, ordenado por evento. El parte de referencia permite trabajar en Excel sin preparar antes el ETL. En `datos/csv_17` hay cuatro tablas de Ámbar, tres de Tándem y dos de Linterna. Los tiempos de Tándem son minutos enteros y los de Ámbar son duraciones de procesos. En Linterna el puntaje es una prioridad. En `datos/csv_18` hay cinco tablas de Ronda y tres de Trazo. Los importes se expresan en céntimos. En `datos/csv_19` hay cuatro tablas de Dársena, dos de Cobalto y tres de Bambú. Los importes de origen están en soles enteros. Al importar en Excel o Power BI, revisa que las fechas sean fechas y los minutos sean números. Los campos vacíos representan valores ausentes.

## Dársena

[facturas_da.csv](csv_19/facturas_da.csv) (540 filas) · [pagos_da.csv](csv_19/pagos_da.csv) (579 filas) · [remesas_da.csv](csv_19/remesas_da.csv) (729 filas) · [socios_da.csv](csv_19/socios_da.csv) (96 filas)

Dársena distribuye insumos a negocios que compran a crédito. Una factura admite varios abonos, correcciones y reclamos. Las áreas trabajan en soles enteros y numeran los días desde el inicio de operaciones.

**facturas_da** contiene una fila por `doc` con socio, día de emisión, vencimiento, importe y marca de disputa. **socios_da** registra zona, clase y límite de crédito por socio.

**pagos_da** ya conserva un solo registro válido por abono. Para un corte, incluye documentos emitidos y abonos con día menor o igual al corte. El saldo es importe menos cobros. La parte pendiente está vencida si `vence` es estrictamente anterior al corte. Solo es exigible si además `disputa` vale 0.

**remesas_da** conserva todas las filas físicas, incluso las repetidas. `fila_da` indica el orden de recepción. Un `abono` puede tener revisiones. `dia` es la fecha económica y `vigente` vale cero cuando se anula.

**Regla de aceptación.** Aplica en este orden los motivos 4 para documento inexistente, 5 para monto no positivo y 1 para copia de la misma pareja de abono y revisión, conservando la menor fila física. De las restantes marca 2 en revisiones superadas y 3 si la última revisión está anulada. Asigna 0 a lo admitido. Las repeticiones de una misma revisión son idénticas salvo su número de fila.

**Ejemplo de lectura**

La factura 2 se emite el día 27 por S/ 490 y vence el día 57. Recibe dos abonos de S/ 245 en los días 44 y 48. Al terminar el día 45 conserva S/ 245 de saldo y aún no ha vencido.

## Cobalto

[cuentas_co.csv](csv_19/cuentas_co.csv) (240 filas) · [meses_co.csv](csv_19/meses_co.csv) (1 250 filas)

Cobalto vende licencias de software por plaza y por mes. Una cuenta puede aumentar su plan, dejar de pagar y volver. Hay ocho cierres mensuales y todos los importes están en soles.

**cuentas_co** tiene una fila por `cuenta`, el canal de captación, el mes de alta y el costo único de adquisición (CAC). **meses_co** contiene una fila por cuenta y mes desde el alta hasta el mes 8. Una fila con cero plazas significa que no paga. Antes del alta no existe observación.

**Reglas.** El ingreso recurrente mensual (MRR) equivale a S/ 30 por plaza contratada. `activas` cuenta las plazas usadas y `consultas` los contactos con soporte. El margen es MRR menos S/ 8 por plaza contratada y S/ 6 por consulta. El CAC se evalúa aparte. Hay baja si se pasa de pagar a cero y retorno si se vuelve a pagar tras una pausa.

**Ejemplo de lectura**

La cuenta 1 se dio de alta en el mes 1 por S/ 135 de CAC. Contrató 4 plazas, usó una y registró 2 consultas. Generó S/ 120 de MRR y S/ 76 de margen ese mes.

## Bambú

[cocina_ba.csv](csv_19/cocina_ba.csv) (560 filas) · [locales_ba.csv](csv_19/locales_ba.csv) (5 filas) · [platos_ba.csv](csv_19/platos_ba.csv) (4 filas)

Bambú prepara cuatro platos en cinco locales. Registra pedidos incluso cuando no puede servirlos. El historial cubre 28 días, en cuatro semanas de siete días. Los importes están en soles enteros.

**cocina_ba** tiene una fila por día, local y plato. Las servidas son el menor valor entre demanda y hechas. Faltantes = demanda menos servidas. Sobrantes = hechas menos servidas. Las devueltas reciben un reembolso completo y no se rescatan.

**platos_ba** indica precio, coste por ración preparada y rescate por sobrante. Cuando `oferta` vale 1 se descuentan S/ 2 del precio. Venta = (servidas − devueltas) × tarifa efectiva. Aporte = venta + sobrantes × rescate − hechas × coste.

**locales_ba** indica el cupo de producción y el costo fijo por local y día. El resultado diario es la suma de aportes de los cuatro platos menos un único fijo. El cupo es una referencia operativa que se puede superar, salvo restricción expresa.

**Ejemplo de lectura**

El día 1 en el local 1 se prepararon 15 raciones del plato 1 y se pidieron 13. Se sirvieron 13 y sobraron dos. Con oferta, el precio baja de S/ 12 a S/ 10. Las dos sobrantes se rescatan a S/ 3 cada una.

## Ronda

[bases_ro.csv](csv_18/bases_ro.csv) (6 filas) · [cal_ro.csv](csv_18/cal_ro.csv) (21 filas) · [conteos_ro.csv](csv_18/conteos_ro.csv) (18 filas) · [recibos_ro.csv](csv_18/recibos_ro.csv) (152 filas) · [viajes_ro.csv](csv_18/viajes_ro.csv) (121 filas)

Ronda presta envases reutilizables a cafeterías. Cada mañana redistribuye la misma flota entre seis bases. En estas tres semanas no compró envases ni dio de baja ninguno. El registro cubre los días 1 a 21 y algunos recibos posteriores permiten comprobar qué ocurrió después.

**Movimiento.** En `viajes_ro` hay una fila por traslado. La cantidad `enviadas` sale de `origen_ro` el día `sale`. El flete se paga una vez por viaje en céntimos de sol. En `recibos_ro` cada fila registra una entrega parcial o completa en la base `destino_ro` del viaje. Suma `recibidas` solo cuando `llega` sea igual o anterior al día de corte.

**Inventario.** `bases_ro` da la apertura del día 1 y la reserva mínima. Cada cierre conserva el saldo anterior, suma entradas y resta salidas. Una base está en alerta solo por debajo del mínimo. En `cal_ro` las semanas terminan en 7, 14 y 21. Los conteos de `conteos_ro` se realizan tras cerrar. Sirven para auditar y no ajustan automáticamente los saldos.

**Ejemplo de lectura.** El viaje 1 sale de Surco hacia Rímac con 12 envases. Los recibos 1 y 2 registran 7 el día 1 y 5 el día 3. Al cerrar el día 2, los últimos cinco siguen en tránsito.

## Trazo

[canales_tr.csv](csv_18/canales_tr.csv) (3 filas) · [pedidos_tr.csv](csv_18/pedidos_tr.csv) (533 filas) · [personas_tr.csv](csv_18/personas_tr.csv) (1 200 filas)

Trazo imprime álbumes de fotos. Sorteó a 1 200 personas entre dos grupos, por separado dentro de Web, App y Tienda. Siguió a cada persona 14 días completos. El objetivo es decidir si conviene repetir la oferta de un cupón de S/ 6.

**Población.** `personas_tr` tiene una fila por persona. `brazo` es el grupo asignado, Control o Cupon. `recibido` indica si llegó el mensaje. Los integrantes de Control nunca lo reciben. En `pedidos_tr` una persona puede aparecer varias veces o ninguna. Cada fila corresponde a un pedido final. Solo se puede canjear una vez, en la primera compra. Los días son relativos a la asignación.

**Dinero.** Los importes están en céntimos de sol. La venta es bruto menos canje. El margen del pedido resta además el costo de producción. El aporte por persona suma los márgenes y resta una vez el costo de contacto de `canales_tr` a cada asignado a Cupon, incluso si no recibió el mensaje o no compró. Control no tiene costo de contacto. Una diferencia entre grupos se calcula como Cupon menos Control.

**Ejemplo de lectura.** La persona 13 está en Web y recibió el cupón. Sus pedidos 2 y 3 tienen días 10 y 13. La persona 2 también fue asignada a Cupon en Web y no recibió el mensaje. Ambas pertenecen al grupo original al comparar la campaña.

## Ámbar

[activos_am.csv](csv_17/activos_am.csv) (12 filas) · [arcos_am.csv](csv_17/arcos_am.csv) (15 filas) · [pruebas_am.csv](csv_17/pruebas_am.csv) (168 filas) · [ventas_am.csv](csv_17/ventas_am.csv) (3 045 filas)

Ámbar embotella jugos. En cada uno de los 14 días procesa una red de activos de datos. El nodo identifica un archivo, una tabla o un informe. Un arco indica que `hijo_am` necesita a `padre_am` **del mismo día**. En `activos_am`, la capa Lago representa Azure Data Lake Storage, SQL representa Azure SQL Database y BI representa Power BI.

**Tiempo.** En un día sin fallos, las fuentes empiezan en el minuto 0. Cada nodo tarda `demora` minutos. Puede empezar al terminar su último padre. Hay recursos en paralelo sin límite en esta simulación. Una unidad de trabajo equivale a un minuto de un nodo.

**Publicación.** Una fila de `pruebas_am` por día y nodo registra solo el fallo propio, incluso cuando falla un padre. El nodo queda bloqueado si falla él o cualquier antecesor. Una vez bloqueado, se cuenta una sola vez. Los informes son los nodos 9 a 12. Para republicar un día tras corregir todas sus causas, vuelve a procesar una sola vez cada nodo afectado.

**Ventas.** `ventas_am` conserva la referencia contable completa, incluso en fechas bloqueadas. Una línea contiene unidades, bruto y descuento de la línea, y costo por unidad, en céntimos de sol. Neto = bruto menos descuento. Margen = neto menos unidades por costo unitario. El informe 9 publica el neto y el 10 publica el margen, cada uno según su propia disponibilidad. Para sumar lo publicado omite los días bloqueados. Muestra una fecha sin publicar como pendiente.

## Tándem

[reservas_ta.csv](csv_17/reservas_ta.csv) (514 filas) · [salas_ta.csv](csv_17/salas_ta.csv) (6 filas) · [turnos_ta.csv](csv_17/turnos_ta.csv) (84 filas)

Tándem alquila seis salas de ensayo durante 14 días. `turnos_ta` tiene una fila por sala y día, incluso al cerrar. El tiempo se mide en minutos desde medianoche. Los límites son múltiplos de diez. Todos los intervalos incluyen el inicio y excluyen el fin. Un turno con `abre = cierra` está cerrado.

**Reservas.** Toma solo las filas de `reservas_ta` con `vigente = 1`. Recorta cada reserva al horario de su sala y día. Es útil si quedan minutos positivos. Dos reservas que solo se tocan no se solapan. Si necesitas una clave única de turno, usa `id_ta = 100 × sala_id + dia`.

**Medidas.** La capacidad es el tiempo abierto. Los minutos reservados suman las duraciones útiles. Los ocupados cuentan una sola vez cada minuto con al menos una reserva. Hay conflicto con dos o más a la vez. El exceso es la diferencia entre reservados y ocupados. El pico es el máximo de reservas simultáneas. Una franja libre es un tramo continuo de apertura sin reservas. Las tasas sin capacidad quedan en blanco.

**Valor.** `salas_ta` fija el precio en soles por una hora. Puedes ofrecer sesiones completas de 60 minutos seguidos dentro de cada hueco libre, sin pausas obligatorias. No hay datos de asistencia ni de cobros.

## Linterna

[clips_li.csv](csv_17/clips_li.csv) (2 000 filas) · [idiomas_li.csv](csv_17/idiomas_li.csv) (3 filas)

Linterna revisa subtítulos. Cada fila de `clips_li` es un clip con un puntaje previo de 0 a 100. Un puntaje alto indica prioridad de revisión. El campo `defecto` se conoce tras una auditoría completa y sirve para evaluar las decisiones. Usarlo para elegir clips anticiparía el resultado.

**Periodos.** Calibración abarca los días 1 a 10 y evaluación los días 11 a 20. Cada periodo se trata como un lote de 1 000 clips. Si toca elegir una política, fíjala con calibración antes de abrir evaluación. Solo los ejercicios que lo indiquen imponen un cupo.

**Costos en soles.** Revisar un clip cuesta 3 y resuelve cualquier defecto. Por cada defecto omitido se paga la penalización `omision` de su idioma en `idiomas_li`. Un clip correcto sin revisar cuesta cero.

**Reglas.** Un umbral u envía a revisión los puntajes mayores o iguales a u. Prueba 0, 5, 10 y así hasta 105, que no envía ninguno. Entre umbrales válidos minimiza el costo total, después el número de revisiones y finalmente elige el umbral más alto. En listas de prioridad, desempata siempre por `clip_id` ascendente.

**Matriz.** En los CSV de comprobación, revision es el gasto en revisión, omite es la penalización y total suma ambos importes. Un positivo es un clip enviado a revisión. VP y FP son revisados con defecto y sin él. FN y VN son omitidos con defecto y sin él. Precisión = VP / (VP + FP). Sensibilidad = VP / (VP + FN). Las razones sin denominador se dejan en blanco.

## Repara

[alias_rp.csv](csv_16/alias_rp.csv) (8 filas) · [capturas_rp.csv](csv_16/capturas_rp.csv) (600 filas) · [depositos_rp.csv](csv_16/depositos_rp.csv) (452 filas) · [metas_rp.csv](csv_16/metas_rp.csv) (28 filas) · [partes_rp.csv](csv_16/partes_rp.csv) (365 filas) · [piezas_rp.csv](csv_16/piezas_rp.csv) (592 filas) · [precios_rp.csv](csv_16/precios_rp.csv) (8 filas) · [sedes_rp.csv](csv_16/sedes_rp.csv) (7 filas)

Repara es una cadena simulada de talleres de celulares. El cierre cubre del 1 al 28 de mayo de 2026. Cada semana son siete días a partir del día 1. El dinero se guarda en céntimos de sol. Las tablas del grupo 16 terminan en `_rp`.

**Recepción.** La API y `capturas_rp` representan el mismo historial. `evento` da el orden de llegada. `lote` es la entrega de origen. Para cada `orden` conserva la mayor `rev` y desempata por el mayor evento. Una repetición de la misma orden y revisión debe tener el mismo contenido comercial. Si difiere, detén el cierre. El orden físico del CSV es irrelevante.

**Limpieza.** Evalúa solo la versión vigente. Quita espacios de los extremos y convierte a mayúsculas sede y tipo. Busca la sede en `sedes_rp.local_rp` y el tipo en `alias_rp.clave_rp`. Admite fechas reales `DD/MM/AAAA` o `AAAA-MM-DD` dentro del cierre. La duración debe ser un entero entre 1 y 600 minutos. Un campo vacío o `NA` nunca equivale a cero.

**Clasificación.** Aplica el primer motivo que corresponda, en este orden. `anulada` si el estado es ANULADA, `sede` si la sucursal no existe, `servicio` si el alias es desconocido, `fecha` si el día no es admisible, `tiempo` si la duración falla y `valida` en los demás casos. En los controles de fallos simultáneos evalúa los cinco indicadores por separado.

**Parte de cierre.** `partes_rp` es el resultado independiente para validar tu ETL o empezar directamente por reportes. Una fila representa una orden válida. Elige la única tarifa de `precios_rp` del servicio vigente en `dia_serv`, con ambos límites incluidos. El bruto es la tarifa y `en_plazo` vale 1 si los minutos no superan la meta. El coste ya suma las piezas de esa orden. El margen resta ese coste al bruto, sin otros gastos.

**Otras fuentes.** `piezas_rp` incluye consumos de órdenes excluidas. `depositos_rp` admite varios abonos por orden y reversiones negativas. Sin movimientos, la suma es cero. `metas_rp` tiene una fila por sucursal y semana, incluso sin actividad. Conserva las siete sucursales en resúmenes por sede. Una tasa sin denominador queda en blanco.

## Racimo

[envios_ra.csv](csv_15/envios_ra.csv) (336 filas) · [bandejas_ra.csv](csv_15/bandejas_ra.csv) (2 256 filas) · [fincas_ra.csv](csv_15/fincas_ra.csv) (12 filas) · [tarifas_ra.csv](csv_15/tarifas_ra.csv) (3 filas)

Racimo liquida envíos de uva a doce fincas durante 28 días. Un lote cubre siete días. Los datos son simulados.

**Estructura.** `envios_ra` tiene una cabecera por envío, incluso cuando llega vacío. En `bandejas_ra` la clave es envío y posición, numerada desde 1. El código de la etiqueta solo debe ser único dentro del envío. El orden del CSV no indica posición. Los JSONL del laboratorio contienen las mismas cabeceras con las bandejas en una lista ordenada.

**Báscula.** Importa `lectura` como texto y usa punto decimal. Convierte `kg` a gramos multiplicando por 1000. Para `g` conserva la cifra. La tara es el peso del envase en gramos. Una tara vacía es desconocida. Solo con unidad admitida y tara informada se obtiene el neto en gramos enteros restando la tara al bruto.

**Prioridad de liquidación.** Asigna el primer motivo aplicable a cada fila. `Duplicada` si se repite la etiqueta dentro del envío (todas sus apariciones), `Unidad` si la unidad no es g ni kg, `SinTara` si falta la tara, `Peso` si el neto es cero o negativo y `Aceptada` en otro caso. El objetivo de peso es orientativo. Una alerta estadística por sí sola nunca anula un pago.

**Liquidación.** `tarifas_ra` indica el objetivo en gramos y el precio en céntimos de sol por kg para cada variedad. Para cada aceptada redondea el producto de gramos netos y precio dividido entre 1000 al céntimo más próximo, con medio hacia arriba. El pago bruto del envío suma esos importes. Descuenta el cargo de `fincas_ra` una sola vez si hubo alguna aceptada. El saldo de un envío vacío es cero.

## Pista

[clubes_pi.csv](csv_15/clubes_pi.csv) (16 filas) · [jornadas_pi.csv](csv_15/jornadas_pi.csv) (1 344 filas) · [avisos_pi.csv](csv_15/avisos_pi.csv) (318 filas)

Pista administra reservas de canchas. Hay ocho pares de clubes, cada uno con un club `Piloto` y uno de `Comparacion`. La asignación no fue aleatoria. El día 1 es lunes. Las semanas tienen siete días y van de la 1 a la 12. Los días 1 a 42 son `Antes` y del 43 al 84 son `Despues`. Los datos son simulados.

**Operación.** `jornadas_pi` registra una fila por club y día. Cada reserva ocupa un cupo y se convierte en asistencia o ausencia. Un día cerrado tiene cero cupos. La tasa de ausencia es 100 × suma de ausencias / suma de reservas, sin valor si el denominador es cero. `celda` concatena grupo y periodo sin espacio, por ejemplo `PilotoAntes`.

**Campaña.** A partir del día 43 los clubes piloto intentan enviar como máximo un SMS por reserva. `avisos_pi` solo incluye jornadas con envíos. Una fila ausente equivale a cero mensajes. Cada intento cuesta 15 céntimos de sol, incluso si falla. Se desconoce qué personas recibieron el SMS o asistieron. `promo` indica que ese club ofreció además una promoción ese día.

**Comparaciones.** `clubes_pi` indica el par y el margen en céntimos por asistencia adicional. Para diferencias en diferencias (DiD), resta al cambio del piloto el cambio de comparación. Cada cambio es la tasa posterior menos la previa. El resultado se expresa en puntos porcentuales (pp). Un valor negativo favorece al piloto. No redondees hasta el final. Para atribuir ese contraste a los SMS necesitarías justificar tendencias paralelas sin intervención y descartar otros cambios diferenciales.

## Butaca

[salas_bu.csv](csv_14/salas_bu.csv) (4 filas) · [funciones_bu.csv](csv_14/funciones_bu.csv) (224 filas) · [mov_bu.csv](csv_14/mov_bu.csv) (1 041 filas) · [medicion_bu.csv](csv_14/medicion_bu.csv) (120 filas)

Butaca programa funciones de cine del día 1 al 28. Cada semana tiene siete días desde el día 1. El calendario didáctico comienza el 1 de enero de 2026. Las cantidades de dinero están en **céntimos de sol**.

**Cartelera.** `salas_bu` identifica cada sala, su aforo y el costo fijo de ofrecer una función. `funciones_bu` contiene una fila por función programada con día, sala, turno y película. Aunque no haya ventas, la función consume su costo y aporta su aforo al denominador.

**Taquilla.** En `mov_bu` se agrupan por función y canal las ventas y las reversas en filas distintas. `id_mov` es único. Las ventas llevan signo positivo y las reversas signo negativo tanto en `entradas` como en `importe_cent`. Para mostrar anulaciones o importes devueltos por separado usa magnitudes positivas. El ingreso neto suma los importes con su signo. El margen descuenta una sola vez el costo por función. La ocupación divide entradas netas entre aforo programado. No hay registro de asistencia física.

**Dos fechas.** `dia` indica cuándo ocurre la función y `dia_carga` cuándo se conoce el movimiento. El cierre del día D incluye las cargas hasta D inclusive. El cierre final utiliza todos los registros. En el ensayo de actualización se releen cada día las funciones de los últimos W días, incluido el actual. La simulación continúa hasta recibir la última carga y supone particiones reemplazadas por completo, sin recargas históricas extraordinarias.

**Rendimiento.** `medicion_bu` contiene pruebas simuladas, independientes de los movimientos. Hay veinte repeticiones por página y modo. Para este ensayo el tiempo total suma `visual_ms` y `origen_ms`. `consultas` cuenta solicitudes al origen y `edad_min` mide antigüedad de los datos. Se cumple el objetivo si el tiempo es como máximo 1 000 ms y la antigüedad no supera 30 minutos. El percentil 95 se calcula por rango más próximo superior, posición 19 entre 20 tiempos ascendentes. Los resultados describen solo este ensayo.

## Estela

[socios_es.csv](csv_14/socios_es.csv) (1 440 filas) · [bajas_es.csv](csv_14/bajas_es.csv) (648 filas) · [planes_es.csv](csv_14/planes_es.csv) (2 filas) · [canales_es.csv](csv_14/canales_es.csv) (3 filas) · [uso_es.csv](csv_14/uso_es.csv) (5 620 filas)

Estela vende suscripciones digitales. Observamos doce meses naturales, numerados del 1 al 12. Todos los importes son **soles**.

**Calendario.** `socios_es` tiene una fila por socio. La cohorte es su mes de alta. Cada alta comienza antes de facturar ese mes. Una baja de `bajas_es` ocurre al final de `mes_baja`, después del cobro y del uso. No hay reingresos ni cambios de plan. Sin fila de baja solo sabemos que sigue activo al final del mes 12. La antigüedad empieza en 1 durante el mes de alta.

**Uso y dinero.** `uso_es` solo contiene meses con sesiones. Dentro de un mes facturable, una fila ausente significa cero sesiones. Fuera de la suscripción no existe ese mes de uso. `planes_es` fija la cuota y el costo mensual por plan. El aporte es la diferencia entre ambos por cada mes facturado. El neto resta al aporte el costo de adquisición de `canales_es` y el costo de la invitación, ambos una sola vez al alta.

**Invitación.** En cada combinación de cohorte y origen se asignaron al azar 20 socios a `Guia` y 20 a `Control`. Invitar cuesta 6 soles por persona asignada a Guia, asista o no. Control no recibe invitación. La asistencia a la bienvenida es voluntaria y se registra durante el primer mes. Compara por grupo asignado salvo que el caso pida otra cosa.

**Retención.** Retenido al cierre de la edad k significa seguir activo después de las bajas de ese mes. En comparaciones directas exige que la cohorte entera haya podido completar k meses, incluidas las bajas tempranas. A tres meses entran las cohortes 1 a 10. Para calcular neto a tres meses limita los cobros a los tres primeros meses de cada socio. Si el encargo pide una curva con censura, utiliza todas las cohortes y respeta sus distintos tiempos observados.

## Muelle

[recorridos.csv](csv_13/recorridos.csv) (336 filas) · [bultos.csv](csv_13/bultos.csv) (1 648 filas) · [peajes.csv](csv_13/peajes.csv) (510 filas) · [contrato_mu.csv](csv_13/contrato_mu.csv) (84 filas) · [intentos_mu.csv](csv_13/intentos_mu.csv) (95 filas)

Muelle transporta paquetes durante 28 días. Cada semana reúne siete días desde el día 1. Los importes están en **céntimos de sol**. Hay dos perspectivas que puedes analizar por separado.

**Operación completa.** Cada fila de `recorridos` representa un viaje identificado por `id_ruta`, con un costo fijo. En `bultos` cada paquete aporta kilos e ingreso por flete. En `peajes` cada cobro aporta un costo. Un viaje puede tener varios paquetes y varios cobros, o ninguno. Su margen es el ingreso menos el fijo y los peajes. Usa los 28 días reconstruidos, salvo que el encargo limite el período.

**Reparto.** Si se pide asignar costos a paquetes, reparte el costo del viaje según los kilos. Trunca cada cuota al céntimo inferior y entrega los céntimos pendientes de uno en uno, en orden de mayor residuo y luego menor `id_bulto`. Los viajes vacíos conservan su costo por separado. El saldo de cada paquete es su flete menos su cuota.

**Publicación histórica.** `contrato_mu` indica las filas y la suma esperadas por día y fuente. Rutas corresponde a `fijo_cent`, Bultos a `flete_cent` y Peajes a `peaje_cent`. En `intentos_mu` los minutos transcurren desde la apertura de cada lote diario. Un intento sirve si terminó en `OK` y coinciden filas e importe. Elige el primer fin válido por día y fuente, con menor intento en caso de empate. Un fallo posterior conserva el resultado válido anterior.

El informe queda listo al completarse la última de las tres fuentes válidas. Hasta el minuto 60 inclusive es puntual. Después suma los minutos que excedan 60. Si falta una fuente, el día queda incompleto, sin hora de publicación ni demora medible. Los archivos físicos de los días 6 a 8 permiten repetir la carga hoy. Su existencia actual no altera el historial.

## Torno

[talleres.csv](csv_13/talleres.csv) (4 filas) · [unidades.csv](csv_13/unidades.csv) (4 800 filas) · [inspecciones.csv](csv_13/inspecciones.csv) (960 filas)

Torno fabrica equipos en cuatro talleres durante seis semanas. `unidades` contiene una fila por equipo producido con su semana, taller, modelo y riesgo previo. `talleres` identifica la ciudad y los importes en **soles**. En `inspecciones` hay una fila por unidad revisada, con la duración en minutos y `falla` igual a 1 si se detectó un defecto o 0 si pasó la prueba. Para el resto se desconoce el resultado.

**Selección.** Dentro de cada grupo de semana, taller y riesgo se eligieron equipos al azar sin reemplazo. Se revisó la mitad de los de riesgo Alto y una décima parte de los de riesgo Bajo. La tasa observada divide las fallas detectadas entre las unidades revisadas. Para estimar el total de fallas, cada detección representa tantas unidades como indica el inverso de su probabilidad de selección. Para la tasa ajustada divide ese total estimado entre la producción conocida del grupo solicitado.

**Escenarios de inspección.** Las fallas detectadas ya se corrigieron. Si se revisa el resto, cada falla adicional descubierta evita una pérdida de `perdida_sol` y cada nueva prueba cuesta `prueba_sol`. Estima las fallas pendientes restando las detectadas a las estimadas. Los beneficios proyectados dependen del muestreo y de los supuestos del escenario. El archivo no revela la cantidad real de fallas que quedan.

## Solana

[plantas.csv](csv_12/plantas.csv) (24 filas) · [registro_sol.csv](csv_12/registro_sol.csv) (768 filas) · [catalogo_sol.csv](csv_12/catalogo_sol.csv) (5 filas) · [accesos_sol.csv](csv_12/accesos_sol.csv) (28 filas)

Solana liquida energía de 24 plantas solares. Se observan 28 días, en cuatro semanas de siete días a partir del día 1. Todos los importes son **céntimos de sol** salvo indicación contraria.

- En `registro_sol` una fila es una versión de la lectura de una planta y un día. La clave de negocio es `id_planta, dia`. El `id_evento` empieza en 1, es único, consecutivo y creciente por orden de llegada. El archivo viene desordenado. El campo `instante` puede repetirse incluso entre lotes. Un lote posterior puede corregir cualquier día anterior.
- Al cierre de un lote, conserva el mayor ID de evento disponible por clave. El estado `Anulada` deja la clave en el historial con cero energía y cero pago. Una versión posterior `Valida` puede reactivarla. Si no se especifica corte, usa los cinco lotes.
- `plantas` indica la zona, el cupo diario en kWh y la tarifa en céntimos por kWh. Para una lectura vigente se pagan los kWh hasta el cupo de esa planta. El excedente queda sin remunerar. No se traslada al día siguiente.
- `catalogo_sol` delimita los ID de evento de cada lote con ambos extremos incluidos. Sus filas y suma de kWh corresponden a la entrada bruta, antes de elegir versiones. Los cinco CSV de `azure/12/entrada` son particiones de `registro_sol.csv`. Usa una sola representación por cálculo.
- `accesos_sol` es un ejercicio ficticio de permisos. Cada fila representa una combinación de perfil, objeto y acción. Un 1 marca lo requerido por el negocio o lo observado en la prueba de acceso efectivo. La matriz no contiene credenciales ni revela qué concesión originó un permiso.

## EcoVoz

[consultas.csv](csv_12/consultas.csv) (4 200 filas) · [contactos.csv](csv_12/contactos.csv) (7 697 filas) · [motivos.csv](csv_12/motivos.csv) (2 filas)

EcoVoz atiende consultas digitales durante 42 días. El minuto 0 abre el día 1 y el último observado es el 60 479. Cada día tiene 1 440 minutos. Las semanas duran siete días. Usa `Antes` para los días 1 a 21 y `Despues` para los días 22 a 42. Atribuye cada consulta al período en que se abrió.

- `consultas` contiene una fila por `id_caso`. La apertura está en `inicio`. En `contactos`, `minuto` es absoluto y `actor` distingue mensajes de Agente y Cliente posteriores a la apertura. Puede faltar una respuesta o haber muchos mensajes. La primera respuesta es el menor minuto de Agente por caso.
- Para el compromiso de 30 minutos, evalúa solo consultas con `inicio + 30 < 60480`, incluso si ya conoces la respuesta de una consulta más reciente. Cumple quien recibe primera respuesta a más tardar en el minuto 30 de espera. Un caso evaluable sin respuesta incumple. La espera de uno sin respuesta queda desconocida.
- Para medir **recontacto**, exige primera respuesta y que `primera + 1440 < 60480`. Cuenta una sola vez cada consulta con al menos un mensaje de Cliente después de esa respuesta y hasta 1 440 minutos después, incluido el extremo superior. Un nuevo mensaje de Agente no reinicia el reloj.
- `motivos` fija `minutos_extra` y `costo_sol` en soles por consulta que vuelve a contactar, sin importar cuántos mensajes envía. Algunas preguntas usan ese mismo costo unitario para simular créditos por demora. Son escenarios separados. No sumes ambos conceptos salvo que se te pida.
- El conjunto no incluye identificador de persona, satisfacción ni hora de resolución. Una primera respuesta no implica que el problema esté resuelto.

## Relevo

[destinos.csv](csv_11/destinos.csv) (6 filas) · [giros.csv](csv_11/giros.csv) (1 329 filas) · [retornos.csv](csv_11/retornos.csv) (1 351 filas) · [control_lago.csv](csv_11/control_lago.csv) (4 filas) · [copias.csv](csv_11/copias.csv) (12 filas)

Relevo presta cajas reutilizables a seis destinos. El corte es el cierre del día 28. Las cuatro semanas abarcan los días 1–7, 8–14, 15–21 y 22–28. No había cajas en circulación al comienzo.

- `giros` contiene un envío por `id_giro` con su día de salida, destino y cantidad enviada. En `destinos` están el plazo en días y la garantía en soles por caja. El último día permitido es `dia_salida + plazo`, incluido. Al cierre de ese día lo pendiente ya cuenta como vencido.
- `retornos` registra cada devolución por `id_retorno`. Un envío admite cero, una o varias devoluciones. Tanto las cajas aptas como las rotas vuelven físicamente. Las aptas liberan la garantía, las rotas consumen su garantía y las pendientes la mantienen retenida. Los importes son garantías, no ventas. Un giro se cierra cuando ha vuelto todo. Para puntualidad considera solo envíos cuyo plazo ha terminado al corte.
- `control_lago` enumera las carpetas previstas y sus totales por semana **de devolución**. Los cuatro archivos de `azure/11/entrada` son particiones del mismo `retornos.csv` consolidado. Usa una sola representación por cálculo.
- `copias` es una bitácora simulada con tres ejecuciones independientes A, B y C, una fila por semana e intento. Una copia correcta debe terminar con estado Correcta y tener tantas filas leídas y copiadas como las previstas. La duración de cada tarea está en segundos. El registro histórico conserva también intentos incompletos.

## Trama

[cotiza.csv](csv_11/cotiza.csv) (2 470 filas) · [confirmadas.csv](csv_11/confirmadas.csv) (1 333 filas) · [impresos.csv](csv_11/impresos.csv) (4 filas)

Trama imprime afiches, libros, postales y lienzos. Se observan 42 días. Cada fila de `cotiza` representa una cotización para un cliente distinto. Al cotizar, cada cliente fue asignado al azar al grupo Base o al grupo Vale. Los importes están en soles.

- En `cotiza`, `lista` es el precio antes del vale y `costo` el costo de producir todo el pedido. En `confirmadas` solo aparecen cotizaciones aceptadas. Se admite aceptar desde el día de la cotización hasta cinco días después, inclusive. Sin coincidencia no hay aceptación observada. Al cierre del día 42 solo las cotizaciones hasta el día 37 completaron toda esta ventana.
- Una aceptación del grupo Vale descuenta S/ 12. Base paga el precio de lista. Ingreso contratado = lista menos descuento. Margen contratado = ingreso contratado menos costo. Las cotizaciones sin aceptación observada aportan cero a ambos. Son importes comprometidos, sin información de pagos.
- `impresos` indica plazo desde la aceptación y penalidad por pedido tardío. El límite es `acepta + plazo`. Un `despacho` igual a 0 indica que sigue pendiente. Al cierre del día 42 se evalúan pedidos con límite menor o igual a 42. Son tardíos si siguen pendientes o salieron después de su límite. Se descuenta la penalidad una sola vez. Aporte al corte = margen contratado menos penalidad ya incurrida. Un plazo de despacho aún abierto podría alterar el resultado futuro.
- Las semanas de cotización son bloques de siete días desde el día 1. Redondea solo al presentar. Para medir conversión conserva todas las cotizaciones de la población elegida.

## Pórtico

[agenda_v1.csv](csv_10/agenda_v1.csv) (2 818 filas) · [agenda_v2.csv](csv_10/agenda_v2.csv) (3 093 filas) · [espacios.csv](csv_10/espacios.csv) (4 filas) · [remesas.csv](csv_10/remesas.csv) (28 filas)

Pórtico alquila escritorios en cuatro sedes. La moneda es el sol peruano (PEN). Cada fila de agenda describe la reserva de un escritorio. Hay 28 días consecutivos, cuatro semanas de siete días. Cada sede abre todos los días de 08:00 a 16:00. En `espacios`, `aforo` es la capacidad simultánea planificada. Trabaja siempre sobre copias.

- Formato 1, días 1 a 14. En `agenda_v1` usa `folio`, `id_sede` y `estado`. Divide `desde_min` y `minutos` entre 30 para obtener el inicio relativo y la duración en bloques. Los minutos del archivo son múltiplos de 30. Convierte `soles` a céntimos. No se recogió el canal. Usa `SinDato`.
- Formato 2, días 15 a 28. En `agenda_v2` usa `codigo` como folio y `oficina` como sede. `inicio_bloque`, `bloques` y `centimos` ya vienen en la unidad final. `situacion` traduce OK a Usada, X a Anulada y F a Ausente. Cualquier otro código queda como estado desconocido. Conserva `canal`. Un folio puede repetirse entre formatos. La clave es **formato y folio**.
- Valida cuatro reglas por fila. La sede debe existir, el estado debe ser Usada, Anulada o Ausente, el intervalo debe iniciar en 0 o después con duración positiva y fin a lo sumo 16, y la tarifa debe ser positiva. Una fila puede fallar varias reglas. Excluye la fila completa si falla cualquiera. Para auditar la recepción, `remesas` informa las filas y la suma de tarifas en céntimos de cada día **antes** de excluir registros, incluidos los negativos.
- En los datos válidos, Usada ocupa los bloques desde el inicio incluido hasta el fin excluido y cobra la tarifa completa. Ausente cobra la mitad y Anulada cero. Ninguna de esas dos ocupa un escritorio. Las tarifas válidas son pares en céntimos. El bloque 0 comienza a las 08:00. Una ocupación superior al aforo es una alerta de revisión y no invalida automáticamente la reserva. Los CSV de resultado usan céntimos enteros.

## Brote

[ramos.csv](csv_10/ramos.csv) (4 filas) · [partidas_flor.csv](csv_10/partidas_flor.csv) (107 filas) · [pedidos_flor.csv](csv_10/pedidos_flor.csv) (112 filas)

Brote vende cuatro tipos de ramos durante 28 días consecutivos. Las semanas son los días 1 a 7, 8 a 14, 15 a 21 y 22 a 28. `ramos` indica el precio y costo por ramo en soles. No hay sustituciones ni inventario inicial.

- En `partidas_flor` cada `lote_flor` llega al abrir el día `llegada_dia`. Se puede vender hasta el cierre de `vence`, inclusive. Se recibe primero, se vende después y al cerrar se retiran como merma las unidades restantes que vencen ese día. Conserva lo demás para mañana.
- En `pedidos_flor` hay una fila por flor y día. `solicitados` incluye toda la demanda registrada, incluso la que no pudo atenderse. `vendidos`, `merma` y `saldo` son los resultados observados. El saldo se mide tras retirar la merma. Las ventas parciales se aceptan y la demanda no cubierta se pierde al cerrar. Un quiebre significa que se vendió menos de lo solicitado.
- La tienda aplica **FEFO**, primero el lote que vence antes. En un escenario **FIFO** se elige el que llegó antes. Para ambas reglas desempata por menor `lote_flor`. En una simulación recalcula las salidas desde las entradas y la demanda. Usa los resultados observados solo para comparar.
- Servicio por unidades = vendidos / solicitados. Aporte = vendidos × (precio − costo) − merma × costo. El stock al cierre sigue en inventario valorado al costo. Ignora gastos fijos e impuestos. Redondea solo al presentar.

## Espuma

[lavados.csv](csv_09/lavados.csv) (1 200 filas) · [cambios.csv](csv_09/cambios.csv) (1 214 filas) · [zonas.csv](csv_09/zonas.csv) (15 filas)

Espuma es una lavandería con nueve locales. Todos los importes son soles enteros. Las tres tablas están desordenadas. Para una prueba de error trabaja sobre una copia.

- `lavados` es la foto inicial, **corte 0**. Cada `id_ticket` identifica un servicio. `dia_servicio` va del 1 al 30 y es independiente del momento en que llega el dato. El aporte de un ticket activo es `importe − costo`. No se incluyen gastos fijos.
- `cambios` simula una captura de cambios (CDC). `id_fila` identifica una recepción física y `lote` el envío. `secuencia` identifica y ordena los eventos del origen. Los cuatro lotes son completos, se confirman en orden y pueden traer copias de eventos del mismo lote o de lotes anteriores. Dos copias legítimas solo pueden diferir en lote e id_fila. Si se contradicen, aparta el conflicto y detén la publicación.
- Para el corte N, considera las recepciones hasta N. Aplica cada secuencia una sola vez en orden ascendente sobre el corte 0. `I` crea un ticket, `U` sustituye su fila completa y `D` muestra la fila que se elimina. Nunca se reutiliza una clave eliminada. Por defecto trabaja en el **corte 4**. En SQL puedes asignar a la foto inicial la secuencia 0 por ticket.
- `zonas` es la dimensión histórica. `id_version` identifica cada período de un local. La zona histórica de un ticket es la vigente el día del servicio, con `inicia ≤ dia_servicio < fin_excl`. El valor 31 cierra el último intervalo. Zona actual significa la vigente el día 30. Usa la histórica salvo que se indique otra cosa.

## Candado

[partidas.csv](csv_09/partidas.csv) (1 200 filas) · [regresos.csv](csv_09/regresos.csv) (919 filas)

Candado opera tres salas de escape. Cada grupo jugó una sola partida inicial. En cada combinación de sala y semana se sortearon 50 grupos para **Base** y 50 para **Pista**, una oferta de ayuda gratuita. Todos los grupos tuvieron 28 días completos de seguimiento y el registro de reservas está cerrado.

- `partidas` tiene una fila por `id_grupo`. `tamano` es el número de jugadores. `uso` y `salio` valen 1 si el grupo usó la ayuda o escapó, respectivamente. `minutos` son los minutos de ocupación, con 60 para los que no salieron. La oferta cuesta S/ 4 por grupo asignado a Pista, la usen o no. En Base cuesta cero.
- En `regresos` cada `id_reserva` es una reserva posterior. `dia_relativo` se cuenta desde la partida de cada grupo. Solo cuentan las filas `Usada`. Una `Anulada` aporta cero. `margen` ya descuenta los costos variables de la nueva reserva, en soles, antes del costo de la oferta.
- El indicador principal es el porcentaje de grupos asignados con al menos una reserva usada entre los días 1 y 14 inclusive. Un grupo sin reservas permanece en el denominador. Suma el margen de **todas** las reservas usadas dentro de la ventana. Neto = margen de regresos menos costo de la oferta una sola vez por grupo. Se excluye la partida inicial del margen.
- Compara Pista menos Base según la asignación original. Usa puntos porcentuales (pp) para la diferencia de tasas. Las ventanas de 7 y 28 días son análisis secundarios. No redondees hasta el final. Los resultados de esta muestra tienen incertidumbre.

## Marea

[pedidos.csv](csv/pedidos.csv) (2 977 filas) · [lineas.csv](csv/lineas.csv) (5 452 filas)

Marea vende café y accesorios. Hay una fila por pedido en `pedidos` y una por posición del pedido en `lineas`. El identificador de una posición es `id_pedido` junto con `linea`. Un mismo producto puede ocupar dos posiciones distintas.

- `fecha` corresponde a la compra. `cliente` es un identificador anónimo y `canal` indica la tienda, la web o la aplicación.
- Solo cuentan los pedidos con `estado = Pagado`. Un pedido pagado y devuelto por completo sigue contando como pedido. El costo de envío se mantiene. En los anulados, ignora los importes cotizados.
- `unidades` incluye las devueltas. `precio`, `descuento` y `costo` son importes **unitarios en soles**. El descuento es un monto. Las devoluciones revierten el ingreso y el costo de las unidades afectadas. Se atribuyen al mes de compra.
- Unidades netas = `unidades − devueltas`. Venta neta = `unidades netas × (precio − descuento)`. Margen de producto = `venta neta − unidades netas × costo`.
- La contribución es el margen de producto menos `envio`, que se paga **una vez por pedido**. Faltan los costos fijos para calcular la utilidad final. Los porcentajes de margen y contribución usan ventas netas como denominador.

## Rayo

[envios.csv](csv/envios.csv) (4 053 filas)

Rayo entrega paquetes en cuatro zonas. `id_envio` identifica un intento de entrega. `fecha` es el día programado, `zona` es el destino, `turno` es Dia o Noche, `operador` identifica al transportista y `km` es la extensión de la ruta.

- `promesa_min` es el tiempo ofrecido. `real_min` es el tiempo transcurrido. Ambos están en minutos enteros.
- Un envío entregado cumple si `real_min ≤ promesa_min`. La puntualidad divide los puntuales entre los entregados. La tasa de cancelación divide los cancelados entre todos los intentos.
- En un envío cancelado, la duración queda vacía y `costo` vale 0 por convenio. En los entregados, `costo` es el gasto de reparto en soles. No uses las rutas anuladas para medir duración o puntualidad.

## Faro

[altas.csv](csv/altas.csv) (2 400 filas) · [eventos.csv](csv/eventos.csv) (5 828 filas)

Faro es una plataforma de audio. `altas` contiene una fila por `id_usuario`, con su `fecha_alta` y `fuente` de adquisición. El registro de actividad termina el **31 de marzo de 2026**, inclusive.

- Cada `id_evento` representa una acción. Un reintento conserva el identificador y los mismos atributos. Dos pagos con identificadores diferentes son válidos, incluso si coinciden día, usuario e importe. Revisa primero si hay datos contradictorios bajo un mismo ID.
- `fecha` es el día del evento, `tipo` puede ser Vista, Lista o Pago. El `importe` en soles solo se registra para un pago. Una persona puede realizar varias acciones o ninguna.
- Para la conversión a siete días, incluye el alta y los seis días siguientes. Solo compara altas con la ventana completa. Cuenta una vez a cada persona que haya pagado en ese plazo. La creación de una lista es opcional.

## Pulso

[tickets.csv](csv/tickets.csv) (2 865 filas)

Pulso registra versiones completas de cada solicitud de soporte. La clave de un cambio es `id_ticket` junto con `version`. Hay reenvíos idénticos y el archivo viene desordenado.

- `apertura` y `carga` son la fecha original y el día en que la versión se hizo visible. Para reconstruir un corte, usa solo filas cargadas hasta ese día y conserva la versión más alta de cada solicitud.
- Una versión `Reabierto` sustituye al cierre anterior. La cola pendiente agrupa `Abierto` y `Reabierto`. El `canal` y la `prioridad` pertenecen al ticket.
- `espera_min` es el tiempo hasta la primera respuesta del ciclo cerrado y solo se registra en `Cerrado`. Su ausencia en casos pendientes no equivale a cero minutos. Se pueden medir cierres vigentes y cambios de estado por separado.

## Nido

[inventario.csv](csv/inventario.csv) (1 080 filas)

Nido abastece tres tiendas. Cada combinación de `fecha`, `sede` y `sku` identifica una fila de inventario diario. Los cuatro códigos de artículo A, B, C y D tienen el mismo significado en las tres sedes.

- `inicial`, `recibidas`, `vendidas` y `final` son cantidades físicas. Las recepciones ocurren antes de las ventas. El saldo de cierre debe ser igual al inicial más las recepciones menos las ventas.
- `precio` y `costo` son importes unitarios en soles. El margen observado se calcula sobre las ventas efectivas.
- Un cierre en cero indica riesgo de falta de existencias. No se conoce a qué hora se agotó el producto ni cuántas personas se quedaron sin comprar. Las ventas observadas pueden subestimar la demanda.

## Tinta

[prueba.csv](csv/prueba.csv) (4 000 filas)

Tinta ensaya dos pantallas de compra. Se asignó a cada `usuario` una sola variante aleatoria, A o B, con probabilidad 50 % para cada una. `dispositivo` se observó antes de la asignación. Todos completaron siete días de seguimiento.

- `compra_7d` y `queja_7d` son indicadores binarios de al menos una compra o queja en los siete días de seguimiento. `gasto_7d` suma los soles gastados en ese período, incluido el cero de quien no compró.
- Unidad de asignación y de análisis = usuario. La métrica principal es la proporción de compradores. Las quejas son un control de calidad. El ingreso medio por usuario sirve de diagnóstico.

## Nébula

[funciones.csv](csv_02/funciones.csv) (252 filas) · [reservas.csv](csv_02/reservas.csv) (9 684 filas)

Nébula opera tres cines. `funciones` contiene una fila por sesión programada del 6 de abril al 17 de mayo de 2026. Cada `id_reserva` en `reservas` representa una butaca para una única `id_funcion`.

- `fecha` es el día de la función. `sede`, `turno`, `titulo` y `aforo` describen la sesión. Incluye todas las funciones con estado `Realizada`, incluso las que no recibieron reservas. Excluye las de estado `Suspendida` del aforo y de los costos. Sus reservas se reembolsaron.
- Una reserva vigente tiene `estado` igual a `Asistio` o `Ausente`. Su `precio` en soles se reconoce como ingreso, aunque el cliente no vaya. Una reserva `Reembolsada` vale cero. Una entrada de tipo `Cortesia` vigente ocupa una plaza reservada y su precio es cero. `tipo` también admite General y Estudiante.
- `cliente` es anónimo. Puede reservar varias butacas o asistir varias veces el mismo día. `anticipacion_dias` indica los días entre la reserva y la función. `canal` indica dónde reservó.
- Ocupación = asistentes / aforo realizado. Ausentismo = ausentes / reservas vigentes. Contribución = ingreso reconocido − `costo_fijo` por función realizada − S/ 3 por asistente. Una tasa sin base queda vacía.

## Pedal

[estaciones.csv](csv_02/estaciones.csv) (6 filas) · [lecturas.csv](csv_02/lecturas.csv) (1 438 filas)

Pedal observa seis estaciones cada día del **4 al 17 de mayo de 2026**, inclusive, a cada hora entera de 6 a 21, hora local. Hay 16 horarios previstos por día y estación. `estaciones` tiene un registro por `id_estacion` con su nombre, zona y capacidad.

- En `lecturas`, el instante se identifica por `id_estacion`, `fecha` y `hora`. `bicis` es el número de bicicletas disponibles en ese momento. Un reenvío exacto es la misma lectura repetida.
- Primero elimina copias idénticas. Si hay varias revisiones de un instante, manda la mayor `revision`. Una contradicción en la misma revisión exige revisión manual. El archivo original no presenta ese conflicto.
- Después valida que `bicis` esté entre 0 y la capacidad, inclusive. Si el último valor es inválido, ese instante se queda sin dato válido. No recuperes un valor anterior. Distingue una observación inválida de un instante sin registro.
- Una observación es crítica si la estación está vacía o llena. Para el porcentaje crítico usa solo observaciones válidas. Para cobertura divide observaciones válidas entre instantes previstos. Una foto por hora no mide la duración exacta de un problema ni la cantidad de viajes.

## Vector

[trabajos.csv](csv_02/trabajos.csv) (1 350 filas) · [tarifas.csv](csv_02/tarifas.csv) (7 filas)

Vector factura servicios técnicos por minuto entre el 1 de abril y el 31 de mayo de 2026. `trabajos` tiene una fila por `id_trabajo`. El servicio, la fecha y los minutos definen el cálculo. `tecnico` es un código anónimo. `cobrado_cent` se expresa en **céntimos de sol**.

- En `tarifas`, cada `id_tarifa` define `centimos_min` para un servicio. `desde` es inclusivo. `hasta` es exclusivo y, si está vacío, la vigencia no tiene fin especificado.
- Una fila solo se puede auditar si coincide con una tarifa. Los casos sin tarifa o con varias se separan y se informa su cobro, sin asumir deuda ni error de importe.
- Para una coincidencia, importe esperado = minutos × tarifa. Diferencia = cobrado − esperado. Un positivo es exceso y un negativo es defecto. Magnitud total = suma de valores absolutos. Conserva céntimos enteros y divide entre 100 solo para mostrar soles.

## Lumen

[cuentas.csv](csv_03/cuentas.csv) (1 800 filas) · [contratos.csv](csv_03/contratos.csv) (5 054 filas)

Lumen vende suscripciones a estudios y agencias. `cuentas` tiene una fila por `id_cuenta`. `origen` es el canal de captación y `segmento` es el tipo de cliente. El padrón incluye cuentas que nunca aparecen activas durante el período.

- `contratos` contiene una fila por cuenta activa y `cierre`. Hay cuatro fotos completas del último día de junio, julio, agosto y septiembre de 2026. Una ausencia en un cierre equivale a cero ingreso recurrente ese día. No conoces los movimientos entre fotos ni la historia anterior a junio.
- `mrr` es el ingreso mensual recurrente contratado en soles al cierre. Los planes (`plan_nombre`) Base, Plus y Pro cuestan S/ 40, 90 y 180 al mes. El MRR no representa cobros ni se suma entre meses para calcular el saldo final.
- Entre dos cierres consecutivos hay baja si la cuenta pasa de activa a ausente. Si reaparece tras una ausencia y existe una foto activa previa, es un regreso. Si no hay foto activa previa, es su primera aparición **observada**. Entre activas compara el importe. Las cuentas ausentes en ambos cortes quedan fuera del movimiento.
- Una tasa sin base queda en blanco. Para tasas de retención y bajas fija la población al inicio de la comparación.

## Andén

[ordenes.csv](csv_03/ordenes.csv) (2 400 filas) · [recepciones.csv](csv_03/recepciones.csv) (3 292 filas)

Andén compra insumos para Centro y Puerto. `ordenes` tiene una fila por `id_orden` con proveedor, almacén, emisión, promesa, unidades pedidas, costo unitario en soles y estado. Todas las anulaciones se conocían al emitir la orden. `recepciones` registra cada lote con su propio `id_recepcion`. Una orden puede tener varios lotes o ninguno.

- Salvo indicación expresa, el corte es el **30 de septiembre de 2026**, inclusive. Evalúa solo órdenes `Vigente` con `fecha_promesa` hasta el corte. Hay registros de octubre en el archivo para que puedas reconstruir la historia. Las fechas corresponden a días locales.
- Unidades aceptadas por lote = `recibidas − rechazadas`. Una orden cumple OTIF (completa y a tiempo) si acumuló al menos lo pedido hasta su promesa, inclusive. OTIF del grupo = órdenes que cumplen / órdenes evaluables. Con cero órdenes deja la tasa en blanco.
- Saldo pendiente por orden = máximo entre cero y lo pedido menos lo aceptado hasta el corte. Valor pendiente = saldo × `costo_unit`. El exceso de una orden no cubre faltantes de otra. El valor pendiente mide insumos por recibir a su costo pactado. No permite inferir deuda, pérdidas ni pagos.

## Forja

[turnos.csv](csv_03/turnos.csv) (240 filas) · [paradas.csv](csv_03/paradas.csv) (540 filas)

Forja opera cuatro máquinas. Hay un `id_turno` por máquina y fecha del 1 de agosto al 29 de septiembre de 2026, ambos incluidos. Cada turno dura 480 minutos. `objetivo` es la meta de piezas buenas. `piezas` incluye las defectuosas. `defectos` cuenta las piezas defectuosas, una sola vez por pieza.

- Cada `id_parada` registra un aviso por `motivo`. El intervalo incluye `inicio_min` y excluye `fin_min`, en minutos enteros relativos al inicio del turno. Recórtalo al intervalo [0, 480). Si al recortar queda vacío, su duración es cero. No traslades tiempo a otro turno.
- Varios avisos pueden cubrir un mismo minuto, incluso con motivos distintos. El tiempo detenido cuenta cada minuto una sola vez por turno. Sin avisos se asumen cero minutos detenidos. Disponibilidad = minutos en marcha / minutos programados.
- Piezas buenas = piezas − defectos. Brecha por turno = máximo entre cero y objetivo menos piezas buenas. Los excedentes no cubren otros turnos salvo que el caso lo autorice. Tasa de defectos = piezas defectuosas / piezas fabricadas. Una tasa sin base queda en blanco.

## Mirador

[cupos.csv](csv_04/cupos.csv) (90 filas) · [estancias.csv](csv_04/estancias.csv) (1 375 filas)

Mirador gestiona tres hoteles. Analiza las **30 noches de noviembre de 2026**. `cupos` tiene una fila por `sede` y `fecha`. La oferta de esa noche es `habitaciones − bloqueadas`. Un cierre completo tiene oferta cero. Una sede abierta puede quedarse vacía.

- En `estancias` cada `id_estancia` corresponde a una habitación y una tarifa fija en soles por noche. Solo cuentan las filas con `estado` igual a `Alojada`. Las cancelaciones no generan ingreso ni ocupación.
- Incluye la noche de `llegada` y excluye la de `salida`. Cuenta únicamente noches del mes, aunque el huésped entre en octubre o salga en diciembre. La comisión se descuenta del ingreso bruto por noche. Directo cobra 0 %, Agencia 10 % y Convenio 5 %. Llamamos neto al ingreso tras comisión, antes de otros costos.
- Ocupación = noches ocupadas / oferta. Tarifa media = ingreso bruto / noches ocupadas. Ingreso neto por habitación disponible = neto / oferta. En los totales divide sumas. Una tasa sin base queda en blanco. Cada noche de cada habitación equivale a una unidad.

## Chispa

[medios.csv](csv_04/medios.csv) (4 filas) · [impactos.csv](csv_04/impactos.csv) (7 374 filas) · [compras.csv](csv_04/compras.csv) (1 617 filas)

Chispa quiere repartir las ventas observadas entre campañas. `medios` registra la inversión total en soles de cada canal. `impactos` contiene una fila por `id_impacto`, con persona, canal y hora. `compras` registra una fila por `id_compra`. El importe es el valor total en soles. Usa únicamente compras de estado `Valida`. Las de estado `Devuelta` se reembolsaron por completo.

- Las horas son enteros desde el comienzo del período. La hora 0 abre el 1 de noviembre de 2026 y la 719 es la última del mes. Las compras se observan desde la hora 72. Los impactos comienzan 72 horas antes de esa primera hora admisible.
- Para cada compra válida considera los impactos de la misma persona desde `hora_compra − 72` hasta `hora_compra`, ambos extremos incluidos. El último impacto gana. Si empatan en hora, gana el mayor identificador. Si se pide el primero, usa la menor hora y luego el menor identificador. Una impresión puede participar en varias compras.
- Si no hay candidato, usa `SinAtribuir`. Es una categoría de conciliación sin inversión asignada. Conserva todos los canales presupuestados aunque no tengan actividad. Retorno sobre inversión publicitaria (ROAS) = ventas atribuidas / inversión. Deja en blanco las razones sin base. La atribución asigna crédito según una regla y por sí sola no mide el efecto causal.

## Nexo

[matriculas.csv](csv_04/matriculas.csv) (1 500 filas) · [intentos.csv](csv_04/intentos.csv) (8 882 filas)

Nexo ofrece cuatro módulos obligatorios, `Datos`, `SQL`, `Modelo` e `Informe`. `matriculas` registra una fila por participante, con `id_matricula`, grupo y modalidad. Todos comienzan el 1 de noviembre de 2026 y pueden presentar los módulos en cualquier orden.

- `intentos` contiene una fila por `id_intento` con nota entera de 0 a 100 y minutos transcurridos desde el inicio. Usa exclusivamente `valido = 1` y `0 ≤ minuto < 40320`. Son 28 días de 1 440 minutos, comenzando en el minuto cero. Hay registros posteriores para practicar el cierre.
- Cada módulo se aprueba si la **mejor** nota válida alcanza 70. Una matrícula certifica si aprueba los cuatro módulos. La primera vez que alcanza ese requisito marca su certificación. Para ordenar intentos empatados en minuto, el menor identificador va primero.
- Una matrícula inicia si tiene algún intento admitido. Completa las evaluaciones si presenta los cuatro módulos, aunque no los apruebe. La tasa de certificación divide certificados entre todas las matrículas del grupo, salvo indicación expresa. Conserva a quienes no iniciaron y deja vacía una tasa sin base. Un módulo ausente no equivale a una nota de cero.

## Senda

[salidas.csv](csv_05/salidas.csv) (756 filas) · [conteos.csv](csv_05/conteos.csv) (5 103 filas)

Senda opera tres rutas ficticias entre el 7 de septiembre y el 18 de octubre de 2026, ambos incluidos. `salidas` contiene una fila por `id_viaje` programado, con fecha, ruta, hora de salida y plazas. Cada día hay seis salidas programadas por ruta. El campo `hora` indica la hora local de partida en formato de 24 horas. Las salidas canceladas no circulan y carecen de conteos. Se desconoce su demanda.

- En `conteos` hay siete paradas por viaje realizado, en orden físico de 1 a 7 aunque el archivo esté mezclado. El bus comienza vacío. Primero `bajan` pasajeros y luego `suben` otros. `sin_plaza` recoge intentos de subir que no pudieron atenderse. No hay identificadores de personas.
- Tras cada parada, pasajeros a bordo = saldo anterior − bajan + suben. `km_tramo` es la distancia desde esa parada hasta la siguiente. La última tiene cero kilómetros y deja el bus vacío. Un tramo lleno llega a las plazas del bus y tiene distancia positiva.
- Pasajero-km = pasajeros a bordo × km del tramo. Plaza-km = plazas × km del tramo. Ocupación de la red = suma de pasajero-km / suma de plaza-km. La tasa de rechazo divide los intentos sin plaza entre los intentos observados, que son subidas más rechazos. Deja en blanco una tasa sin base.

## Lumbre

[tiendas.csv](csv_05/tiendas.csv) (24 filas) · [hornadas.csv](csv_05/hornadas.csv) (1 344 filas)

Lumbre ensayó una rebaja al final del día en 24 panaderías ficticias. `tiendas` contiene 12 parejas de locales similares dentro de cada zona. En cada pareja una tienda se asignó al azar a Piloto y la otra a Control. La asignación se mantiene incluso cuando falla la aplicación de la rebaja.

- En `hornadas` hay una fila por tienda y día. Un «día de tienda» equivale a una fecha de operación de un local. La etapa `Antes` va del 7 de septiembre al 4 de octubre de 2026. `Durante` va del 5 de octubre al 1 de noviembre. Ambas incluyen 28 días. Las unidades `tempranas` se venden a S/ 5. Las unidades `finales` se venden a S/ 3 si `rebaja = 1` y a S/ 5 en caso contrario.
- La merma son las unidades `producidas` menos las vendidas en ambos horarios. Producir cada unidad cuesta S/ 2. Desechar cada sobrante cuesta S/ 1. El programa cuesta S/ 8 por día y tienda de Piloto durante el ensayo, incluso si la rebaja no llegó a activarse. Antes y en Control ese costo es cero.
- Aporte = ingreso − costo de producción − descarte − programa. No se registran otros costos. Considera agotado un día con merma cero. Los registros no permiten medir la demanda que se perdió tras el agotamiento.
- Cuando se pida el cambio ajustado, calcula (Durante − Antes) de Piloto menos (Durante − Antes) de Control, usando la misma unidad y cobertura. Para una tasa sin base deja la celda vacía.

## Starbucks

[starbucks.csv](publicos/starbucks.csv) · [Starbucks · Resultados del cuarto trimestre fiscal de 2024, Norteamérica](https://investor.starbucks.com/news/financial-releases/news-details/2024/Starbucks-Reports-Q4-and-Full-Fiscal-Year-2024-Results/)

Norteamérica, cuarto trimestre fiscal de 2024 frente al mismo trimestre fiscal de 2023. Variaciones interanuales de tiendas comparables. La empresa presenta los porcentajes redondeados.

| Indicador | Cambio |
|---|---:|
| Ventas comparables | −6 % |
| Transacciones comparables | −10 % |
| Ticket promedio | +4 % |

Una variación de −10 en el CSV significa una caída de 10 %. Usa un índice de 100 en el período de partida. El ticket mide el importe medio por transacción.

Las cifras proceden de la publicación histórica indicada en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Duolingo

[duolingo.csv](publicos/duolingo.csv) · [Duolingo · Carta del cuarto trimestre de 2024, métricas operativas en la SEC](https://www.sec.gov/Archives/edgar/data/1562088/000156208825000039/q4fy24duolingo12-31x24shar.htm)

La carta trimestral presenta las métricas de usuarios activos diarios (DAU) y mensuales (MAU), ambas expresadas en millones. Para este caso se usan las cifras trimestrales publicadas.

| Período | DAU en millones | MAU en millones |
|---|---:|---:|
| 4T de 2023 | 26,9 | 88,4 |
| 4T de 2024 | 40,5 | 116,7 |

El cociente DAU/MAU es una medida agregada de frecuencia de uso. Este extracto no incluye la historia individual de los usuarios.

Las cifras proceden de la publicación histórica indicada en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Airbnb

[airbnb.csv](publicos/airbnb.csv) · [Airbnb · Resultados de 2024, tabla anual de indicadores operativos en la SEC](https://www.sec.gov/Archives/edgar/data/1559720/000119312525026054/d915198dex991.htm)

Cifras anuales redondeadas. Una unidad en este caso corresponde al indicador combinado de noches y experiencias reservadas. GBV significa valor bruto de las reservas.

| Año | Noches y experiencias reservadas, millones | GBV, millones de USD |
|---|---:|---:|
| 2023 | 448,2 | 73 300 |
| 2024 | 491,5 | 81 800 |

Los importes publicados en miles de millones de dólares se expresan aquí en millones para facilitar la división. La unidad combinada incluye experiencias.

Las cifras proceden de la publicación histórica indicada en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Delta Air Lines

[delta.csv](publicos/delta.csv) · [Delta Air Lines · Resultados del trimestre de diciembre de 2024, estadísticas operativas](https://ir.delta.com/news/news-details/2025/Delta-Air-Lines-Announces-December-Quarter-and-Full-Year-2024-Financial-Results/default.aspx)

Trimestres terminados el 31 de diciembre de cada año. RPM mide las millas recorridas por pasajeros de pago. ASM mide millas de asientos disponibles. El factor de ocupación es RPM dividido entre ASM.

| Período | RPM en millones | ASM en millones | Ocupación publicada |
|---|---:|---:|---:|
| 4T de 2023 | 57 655 | 68 462 | 84 % |
| 4T de 2024 | 60 387 | 72 035 | 84 % |

El factor de ocupación se presenta redondeado a un porcentaje entero. Los dos volúmenes también se publican con precisión limitada.

Las cifras proceden de la publicación histórica indicada en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Acorde

[pulseras.csv](csv_06/pulseras.csv) (480 filas) · [movimientos.csv](csv_06/movimientos.csv) (3 603 filas)

Acorde es un festival ficticio de diez horas. Cada una de sus 480 pulseras tiene un tipo de pase y un saldo inicial en soles antes del minuto 0. Una pulsera puede no tener movimientos. El saldo sin gastar sigue perteneciendo a su titular.

- Cada fila de `movimientos` es un apunte identificado por `id_mov`. Los importes en `soles` son positivos. Recarga, Recibe y Reembolso aumentan el saldo. Compra y Envia lo reducen. Ordena por `minuto` y luego por `id_mov` ascendente dentro de cada pulsera. Los minutos van de 0 a 599. La hora 0 comprende los minutos 0 a 59.
- En una transferencia, Recibe apunta mediante `referencia` al `id_mov` de Envia. Las dos pulseras son distintas, el minuto y el monto coinciden. Cada envío tiene una recepción. Los movimientos internos no generan ventas. Cada Reembolso revierte íntegramente una Compra de la misma pulsera y rubro, como máximo una vez. Su `referencia` identifica esa compra. El resto de referencias vale cero.
- La venta neta suma compras y resta reembolsos en el minuto en que se registra cada uno. Recargas y saldos iniciales son fondos para gastar. Salvo indicación, usa los seis lotes. En un corte provisional incluye lotes hasta el indicado, aunque falte algún apunte relacionado.
- `lote` indica el orden de llegada al sistema. Los lotes 1 a 5 cubren intervalos de 120 minutos desde la apertura. Un apunte puede llegar en el lote siguiente, incluso en el 6. Cada lote entregado es completo e inmutable. Los archivos están desordenados. Los códigos del CSV omiten tildes.

## Órbita

[equipos.csv](csv_06/equipos.csv) (12 filas) · [solicitudes.csv](csv_06/solicitudes.csv) (720 filas) · [pronosticos.csv](csv_06/pronosticos.csv) (3 202 filas)

Órbita alquila equipos audiovisuales. Cada fila de `solicitudes` describe la demanda completa de un modelo (`id_equipo`) en una sede y una semana, incluidas las solicitudes sin atender. Hay 12 modelos, 3 sedes y 20 semanas. `especial=1` identifica una feria anunciada de antemano. Cada unidad cubre una solicitud semanal. Los excedentes no se trasladan entre sedes, equipos ni semanas.

- `pronosticos` contiene versiones de dos métodos, Eco y Cima. La clave de una versión incluye modelo, sede, semana, método y `desfase` en días respecto al inicio de esa semana. Usa la última versión disponible **antes** del inicio. La de −1 reemplaza a la de −7 cuando existe. La de +7 ya conoce el cierre y solo sirve para auditoría. No sumes versiones ni los dos métodos.
- El error es previsto menos demanda. El sesgo total suma errores con signo. El error absoluto total suma sus magnitudes. WAPE = 100 × suma de errores absolutos / suma de demanda, expresado como porcentaje. Conserva los errores con demanda cero. Si el denominador agregado es cero, deja la tasa vacía.
- Si se reserva lo previsto, los faltantes son la parte positiva de demanda menos previsto. Los sobrantes son la parte positiva de previsto menos demanda. En `equipos` están los costos hipotéticos en soles por unidad. Costo semanal de desajuste = faltantes × `costo_falta` + sobrantes × `costo_sobra`. Calcula por fila antes de sumar.
- Por defecto usa las 20 semanas. Cuando se pida validar una decisión, elige la regla solo con las semanas 1 a 16 y evalúala sin cambios de la 17 a la 20. El CSV usa `Camara` sin tilde.

## Nintendo

[nintendo.csv](publicos/nintendo.csv) · [Nintendo · Proyección de agosto de 2023, página 8](https://www.nintendo.co.jp/ir/pdf/2023/230803_2e.pdf#page=8) · [Nintendo · Cierre presentado en mayo de 2024, página 8](https://www.nintendo.co.jp/ir/pdf/2024/240507_3e.pdf#page=8)

Ventas de unidades de la familia Nintendo Switch en millones. FY24 corresponde al ejercicio cerrado en marzo de 2024. La previsión es la publicada en agosto de 2023 para ese ejercicio. FY23 es el ejercicio anterior. Usa cifras publicadas con dos decimales.

| Categoría | Real FY23 | Previsión FY24 | Real FY24 |
|---|---:|---:|---:|
| Hardware | 17,97 | 15,00 | 15,70 |
| Software | 213,96 | 180,00 | 199,67 |

Mide la desviación relativa frente al plan como (real − previsión) / previsión. Para crecimiento interanual usa como base el real anterior. Los volúmenes de software incluyen unidades vendidas junto con otros productos. No permiten identificar compradores únicos.

Las cifras proceden de las fuentes indicadas en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Mercado Libre

[mercadolibre.csv](publicos/mercadolibre.csv) · [MercadoLibre · Formulario 10-K de 2025, página 43, SEC](https://www.sec.gov/Archives/edgar/data/1099590/000109959026000006/meli-20251231.htm)

Ingresos netos e ingresos financieros por segmento geográfico, en millones de dólares estadounidenses, ejercicios cerrados en diciembre. El informe consolida 20 777 en 2024 y 28 893 en 2025.

| Segmento | 2024 | 2025 |
|---|---:|---:|
| Brasil | 11 406 | 15 201 |
| México | 4 664 | 6 475 |
| Argentina | 3 818 | 5 962 |
| Otros países | 889 | 1 255 |

Usa los importes publicados en USD. Las cifras reúnen comercio y servicios financieros. El segmento Otros reúne varios países.

Las cifras proceden de las fuentes indicadas en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Spotify

[spotify.csv](publicos/spotify.csv) · [Spotify · Resultados del cuarto trimestre de 2024](https://newsroom.spotify.com/2025-02-04/spotify-reports-fourth-quarter-2024-earnings/) · [Spotify · Resultados del cuarto trimestre de 2023](https://newsroom.spotify.com/2024-02-06/spotify-reports-fourth-quarter-2023-earnings/)

Datos redondeados de los comunicados trimestrales. Los ingresos, originalmente expresados en miles de millones de euros, se convierten aquí a millones. El comunicado de 2024 informa una mejora interanual de 555 puntos básicos de margen bruto.

| Período | Ingresos en millones de EUR | Margen bruto |
|---|---:|---:|
| 4T de 2023 | 3 700 | 26,7 % |
| 4T de 2024 | 4 200 | 32,2 % |

Un punto porcentual equivale a 100 puntos básicos. Beneficio bruto estimado = ingresos × margen bruto en forma decimal.

Las cifras proceden de las fuentes indicadas en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Voltio

[recargas.csv](csv_07/recargas.csv) (4 069 filas) · [vigencias.csv](csv_07/vigencias.csv) (631 filas) · [planes.csv](csv_07/planes.csv) (3 filas)

Voltio opera cuatro puntos de recarga eléctrica. El archivo `recargas` registra una fila por sesión, con su socio, día (1 a 60), punto, energía en kWh y cobro en céntimos de sol. Puede haber varias sesiones de un mismo socio el mismo día. Los identificadores distinguen sesiones y no representan horas.

- `vigencias` indica qué plan tenía cada socio. Una versión se identifica por `id_socio` y `dia_inicio`. Rige desde el inicio del primer día **hasta antes** de `dia_fin`. El valor 61 cubre el día 60. Hay 300 socios, con identificadores del 1 al 300. Cada socio debe tener exactamente un plan cada día. Llamamos día de cambio al primer día de una versión que comienza después del 1.
- En `planes` las tarifas por nivel son constantes. Importe correcto por sesión = `fijo_cent + kwh × kwh_cent`. El fijo se aplica incluso en una segunda sesión del día. No hay otros cargos. Todas las columnas monetarias y los resultados se expresan en céntimos salvo indicación. S/ 1 equivale a 100 céntimos.
- Diferencia = cobrado menos correcto. Un error es una sesión con diferencia distinta de cero. Exceso = parte positiva de la diferencia. Defecto = magnitud de la parte negativa. Calcula ambos antes de agrupar. La tasa de error divide sesiones con error entre sesiones. Deja vacía una tasa sin base.
- Los archivos vienen desordenados. En ejercicios con alteraciones usa una copia temporal y parte siempre de los originales.

## Lomo Azul

[cestas.csv](csv_07/cestas.csv) (2 400 filas) · [detalle.csv](csv_07/detalle.csv) (5 642 filas) · [libros.csv](csv_07/libros.csv) (12 filas)

Lomo Azul es una librería ficticia. `cestas` incluye todas las compras de 12 semanas por canal. Cada fila de `detalle` se identifica por cesta y posición. Un título puede ocupar varias posiciones y una posición puede contener varios ejemplares. `libros` contiene precios y costos unitarios en soles. El código `Bambu` aparece sin tilde.

- Cada unidad devuelta revierte su precio y su costo en la semana de compra. Los retornos ya están cerrados. Suma `unidades − devueltas` por cesta y libro. El libro está presente si conserva al menos una unidad. Una cesta es válida si conserva algún libro. En ventas y margen las cestas vacías aportan cero. Margen = unidades netas × (precio − costo), antes de cualquier promoción hipotética.
- Un par A y B requiere dos títulos distintos. Cuenta una vez por cesta, sin importar copias ni orden. Representa el par con el identificador menor primero. Para una recomendación sí importa la dirección. De forma predeterminada usa las cestas válidas del segmento estudiado, incluidas las de un solo título.
- Para N cestas válidas, A y B representan las cantidades de cestas con cada título y J las que tienen ambos. **Soporte** = J/N. **Confianza de A hacia B** = J/A. **Afinidad (lift)** = (J/A) / (B/N). Un valor de 1 indica que B aparece con la misma frecuencia entre quienes llevan A y en la base. Una asociación no demuestra que recomendar provoque compras adicionales. Si falta denominador, deja el indicador vacío.

## Costco

[costco.csv](publicos/costco.csv) · [Costco · Resultados del cuarto trimestre y año fiscal 2024, estado de operaciones](https://investor.costco.com/news/news-details/2024/Costco-Wholesale-Corporation-Reports-Fourth-Quarter-and-Fiscal-Year-2024-Operating-Results/default.aspx)

Ventas netas en millones de dólares estadounidenses. Los ejercicios fiscales terminaron el 3 de septiembre de 2023 y el 1 de septiembre de 2024. El cuarto trimestre ya forma parte del total anual.

| Período fiscal | Semanas | Ventas netas |
|---|---:|---:|
| T4 2023 | 17 | 77 430 |
| T4 2024 | 16 | 78 185 |
| Año 2023 | 53 | 237 710 |
| Año 2024 | 52 | 249 625 |

Las cifras proceden de las fuentes indicadas en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Amazon

[amazon.csv](publicos/amazon.csv) · [Amazon · Información por segmentos de 2024 depositada en la SEC](https://www.sec.gov/Archives/edgar/data/1018724/000101872425000004/R34.htm)

Cifras de los ejercicios terminados el 31 de diciembre en millones de USD. Operativo significa resultado operativo. La fila consolidada permite comprobar la suma de los tres segmentos.

| Segmento | Ventas netas 2024 | Operativo 2023 | Operativo 2024 |
|---|---:|---:|---:|
| Norteamérica | 387 497 | 14 877 | 24 967 |
| Internacional | 142 906 | −2 656 | 3 792 |
| AWS | 107 556 | 24 631 | 39 834 |
| Consolidado | 637 959 | 36 852 | 68 593 |

Las cifras proceden de las fuentes indicadas en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## McDonald's

[mcdonalds.csv](publicos/mcdonalds.csv) · [McDonald's · Informe anual 2024, Consolidated Statement of Income](https://corporate.mcdonalds.com/content/dam/sites/corp/nfl/pdf/McD%20-%202024%20Annual%20Report%20to%20Shareholders.pdf)

Ingresos consolidados publicados en millones de USD, ejercicios terminados el 31 de diciembre. La primera fila contiene los ingresos que la empresa reconoce por franquicias. Las ventas que los franquiciados cobran a sus clientes quedan fuera de esa fila. Los importes se publican redondeados en millones.

| Rubro | 2023 | 2024 |
|---|---:|---:|
| Franquicias | 15 437 | 15 715 |
| Restaurantes propios | 9 742 | 9 782 |
| Otros | 316 | 423 |
| Total publicado | 25 494 | 25 920 |

Las cifras proceden de las fuentes indicadas en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Brinco

[articulos.csv](csv_08/articulos.csv) (18 filas) · [montaje.csv](csv_08/montaje.csv) (30 filas) · [encargos.csv](csv_08/encargos.csv) (96 filas)

Brinco fabrica tres kits de robótica. En `articulos` cada `id_item` es una pieza comprada, un módulo que se arma en el taller o un kit para vender. Los códigos sin tilde se conservan en los CSV.

- En `montaje` una fila dice cuántas unidades del `hijo` necesita **una unidad** del `padre`. Los módulos contienen otras piezas o módulos. Multiplica cantidades a lo largo de cada ruta y suma las rutas que terminan en la misma pieza. La estructura original no tiene ciclos. Los kits 21, 22 y 23 son Rana, Lince y Búho.
- El `costo` es por pieza y el `precio` es por kit, ambos en soles. Los ceros de módulos y kits en costo indican que su costo se calcula a partir de los componentes. Aporte por kit = precio menos costo de sus piezas. No se incluyen mano de obra, gastos fijos ni impuestos.
- Cada `id_encargo` pide unidades de un solo kit. Usa solo encargos en estado `Firme` en los días 1 a 12. La demanda puede superar el inventario. Un aporte calculado sobre toda la demanda es potencial. Si se pide atender por orden, usa día e identificador ascendentes. Un encargo se entrega completo salvo indicación contraria.
- El `stock` es el inventario inicial compartido por todos los kits antes del día 1. No hay módulos armados. Sin compras, no hay reposiciones. Cuando se autorice comprar, el proveedor entrega antes de producir y solo vende múltiplos de `paquete` al mismo costo por pieza. El sobrante se conserva.

## Prisma

[visitas.csv](csv_08/visitas.csv) (4 800 filas) · [opiniones.csv](csv_08/opiniones.csv) (4 237 filas)

El museo Prisma estudia dos etapas de 28 días, `Antes` (1 a 28) y `Ahora` (29 a 56). `visitas` registra una fila por visita, su modalidad (Guiada o Libre) y la primera sala que recorrió. Una visita se identifica con `id_visita`. No hay identificador de persona. La semana 1 cubre los días 1 a 7.

- En `opiniones` puede haber varios movimientos por visita o ninguno. Conserva el último por `minuto` desde la salida y, en empate, el mayor `id_opinion`. Los archivos están desordenados. Elige la versión final antes de interpretar su estado.
- `Enviada` tiene nota de 1 a 5. `Retirada` lleva un 0 técnico e invalida la opinión anterior. Una visita es **válida para medir satisfacción** si su último movimiento es Enviada. Las visitas sin movimiento y las retiradas se distinguen al evaluar cobertura. Ambas permanecen en el total de visitas. No interpretes el 0 como una nota.
- Una opinión alta tiene nota 4 o 5. Satisfacción = altas / válidas. Respuesta = válidas / visitas. Si el denominador es cero deja la tasa vacía. Al comparar etapas, resta Antes de Ahora. Conserva toda la precisión hasta el final y expresa las diferencias entre tasas en puntos porcentuales (pp).
- Todos los movimientos ya llegaron al cierre del estudio. Las opiniones se atribuyen al día de la visita. Los dos períodos son observacionales. Para cualquier cambio de supuestos trabaja sobre copias.

## Machupicchu

[machupicchu.csv](publicos/machupicchu.csv) · [Dirección Desconcentrada de Cultura de Cusco · Diagnóstico del Plan Maestro, gráfico de visitantes 2015 a 2024, página 95](https://www.culturacusco.gob.pe/wp-content/uploads/2026/06/Diagnostico-Estrategico-Final-PLAN-MAESTRO-DEL-SHM-PANM-2026-AL-2031.pdf#page=95)

Llegadas al Santuario Histórico de Machupicchu. El gráfico del Ministerio de Cultura, elaborado por MINCETUR, presenta cantidades redondeadas en **miles**. Para comparar el conjunto, utiliza el total mostrado.

| Año | Nacionales | Extranjeros | Total |
|---|---:|---:|---:|
| 2019 | 370 | 1 216 | 1 585 |
| 2023 | 294 | 662 | 956 |
| 2024 | 359 | 1 149 | 1 508 |

Las cifras proceden de las fuentes indicadas en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## LEGO

[lego.csv](publicos/lego.csv) · [The LEGO Group · Informe anual 2024, estado de resultados, página 20](https://www.lego.com/cdn/cs/aboutus/assets/blt1cdf90a38318ef56/the_LEGO_Group_Annual_Report_2024.pdf#page=20)

Ejercicios de enero a diciembre. Importes en millones de coronas danesas. Los costos y gastos están expresados como magnitudes positivas para restarlos una vez.

| Año | Ingresos | Producción | Ventas y distribución | Administración y TI | Otros gastos operativos | Resultado operativo |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | 65 914 | 21 056 | 20 618 | 5 185 | 1 947 | 17 108 |
| 2024 | 74 325 | 23 570 | 23 438 | 6 100 | 2 476 | 18 741 |

Las cifras proceden de las fuentes indicadas en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

## Apple

[apple.csv](publicos/apple.csv) · [Apple · Formulario 10-K del ejercicio 2024, estado consolidado de operaciones en la SEC](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm)

Ventas netas y costo de ventas en millones de dólares estadounidenses. Los ejercicios fiscales terminaron el 30 de septiembre de 2023 y el 28 de septiembre de 2024.

| Ejercicio | Línea | Ventas | Costo de ventas |
|---|---|---:|---:|
| 2023 | Productos | 298 085 | 189 282 |
| 2023 | Servicios | 85 200 | 24 855 |
| 2024 | Productos | 294 866 | 185 233 |
| 2024 | Servicios | 96 169 | 25 119 |

Las cifras proceden de las fuentes indicadas en la ficha. El encargo y la conversación de trabajo son ficticios. Puedes resolverlo sin internet. En el CSV los decimales llevan punto. Conserva toda la precisión en los cálculos y redondea al presentar.

[Preparar el entorno](../guia/EMPIEZA.md) · [Índice](../README.md)
