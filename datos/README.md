# Diccionario de datos

Los negocios y los datos son ficticios. Los archivos contienen 41 392 filas en catorce tablas y usan coma como separador, UTF-8, fechas AAAA-MM-DD e importes enteros en soles o, en Vector, en céntimos. Cada caso es independiente. No unas clientes, artículos ni canales de empresas diferentes por coincidencia de nombres.

Los primeros ocho CSV están en `datos/csv`. El primer bloque operativo cubre de enero a marzo de 2026. Los seis CSV nuevos de Nébula, Pedal y Vector están en `datos/csv_02` y cubren períodos entre abril y mayo. El experimento de Tinta se entrega como un corte independiente con siete días completos por usuario. Al importar en Excel o Power BI, revisa que las fechas sean fechas y los minutos sean números. Los campos vacíos representan valores ausentes.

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

[Preparar el entorno](../guia/EMPIEZA.md) · [Índice](../README.md)
