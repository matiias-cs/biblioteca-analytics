# Jupyter · 137 cuadernos de práctica

En la biblioteca completa encontrarás **104 retos, 30 miniproyectos y 3 simulaciones**. Son las mismas actividades de la biblioteca con un espacio para resolverlas. Conservan sus identificadores, reglas y soluciones de referencia.

Para la entrega final comienza con [RT-428](RT-428.ipynb) si te interesa la limpieza o [RT-433](RT-433.ipynb) para analizar cohortes. Sus diez cuadernos incluyen el caso, el ejemplo y una solución razonada al final. Para ejecutar las referencias externas, conserva `soporte19.py` junto a los programas en `soluciones/codigo`.

En los diez cuadernos de la entrega 18, el caso y un ejemplo preceden al encargo. Al final encontrarás la solución desplegable. Prueba [RT-404](RT-404.ipynb) si prefieres trabajar con inventarios o [RT-419](RT-419.ipynb) si te interesa el recorrido del cliente.

Elige [RT-002](RT-002.ipynb) para auditar el cobro de una plataforma de audio, [RT-086](RT-086.ipynb) si prefieres empezar con orientación o [SE-003](SE-003.ipynb) si tienes una hora y te apetece resolver un incidente. Para PySpark empieza por [RT-158](RT-158.ipynb).

## Abre tu primera práctica

1. Extrae **todo el ZIP** en una carpeta nueva. Abre la carpeta que contiene `INICIO.html`, `datos` y `cuadernos`. Conserva esos elementos juntos.
2. En VS Code, con las extensiones Python y Jupyter, abre un archivo `.ipynb` de esta carpeta y selecciona el kernel de tu entorno de Python. En JupyterLab, abre ese mismo archivo desde el explorador de la izquierda.
3. Ejecuta las celdas de preparación con **Mayús + Enter**. Verás una muestra de cada tabla. Escribe tu análisis en las celdas vacías. Para editar un texto, haz doble clic en su celda y pulsa Mayús + Enter al terminar.
4. Guarda tu copia con otro nombre dentro de `cuadernos`. Antes de dar por cerrado el caso, reinicia el kernel y ejecuta todo desde el principio.

### Si aún tienes que preparar Python

En una terminal con tu entorno de Python activo, instala las dependencias una sola vez. Elige ese mismo entorno como kernel. Los cuadernos de pandas utilizan pandas y, en las simulaciones estadísticas, NumPy. Matplotlib queda disponible para tus gráficos.

```bash
python -m pip install jupyterlab pandas numpy matplotlib
```

Para usar JupyterLab, ejecuta `python -m jupyterlab` desde la carpeta de la biblioteca. Si ya trabajas en VS Code puedes instalar `ipykernel` en lugar de `jupyterlab`.

**Solo para los catorce cuadernos de PySpark** · Las pruebas locales se hicieron con Python 3.12 y PySpark 3.5.5. Necesitas además Java en el entorno. Revisa que `java -version` funcione en tu terminal y que `JAVA_HOME`, si lo tienes definido, apunte a esa instalación. Si usas un entorno con otra versión de Python, puedes crear uno aparte para estas prácticas.

```bash
python -m pip install pyspark==3.5.5
```

La sesión Spark se inicia en modo local. Para RT-240 se incluye una simulación con pandas que puedes resolver sin una cuenta de Azure. Los proyectos que combinan Python con Excel, Power BI o SQL conservan sus entregables en esas herramientas.

## Elige cuánto apoyo necesitas

- **Guiada** · Trabaja por etapas con una comprobación concreta en cada una.
- **Semiguiada** · Ensaya una primera versión y comprueba cómo responde a un caso especial.
- **Independiente** · Decide el método, construye tus pruebas y explica tus conclusiones.
- **Exploratoria** · Escribe primero tu hipótesis y los criterios de comparación.
- **Simulaciones** · Abre una ronda cada 20 minutos y registra tu decisión antes de consultar la siguiente.

Las pistas son opcionales. El último apartado enlaza a la solución escrita y al código de referencia, que permanecen fuera del cuaderno.

## Comprueba tus resultados

Cada cuaderno tiene una pregunta numérica. En la celda de respuesta, reemplaza `None` por tu cálculo y ejecuta también la celda siguiente. Para un porcentaje, escribe por ejemplo `35.2` si obtuviste 35,2 %. El control admite también una coma decimal en un texto. Conserva el signo y la unidad solicitados.

En 128 cuadernos puedes asignar a `resultado` un DataFrame de pandas o Spark con las columnas solicitadas. El orden de las filas es libre. El control compara nombres y orden de columnas, claves y valores. Si el índice contiene tu identificador, conviértelo en columna antes de validar. En Spark se recoge solo el resumen acotado. Exportar un CSV es opcional para la comprobación en el navegador.

Los controles leen la referencia de `INICIO.html` en tu equipo. No guardan resultados en el índice. Marca tu avance en **Mi progreso** y guarda tus cuadernos por separado. Si cambias de versión, exporta antes las notas y estados a JSON y conserva tus archivos de trabajo.

### Si algo no carga

- **Falta un módulo** · Comprueba el intérprete del kernel con `import sys` y `print(sys.executable)`. Instala el paquete en ese entorno y reinicia el kernel.
- **No encuentra los datos** · Abre la carpeta extraída completa. Si iniciaste Jupyter en otra ubicación, cambia `inicio` en la primera celda por la ruta de la carpeta que contiene `INICIO.html`. En Windows puedes usar `Path(r"C:\Estudio\biblioteca-analytics")`.
- **No ves el desplegable de una pista o una ronda** · Haz doble clic en la celda Markdown para leer el texto y Mayús + Enter para volver a la vista normal.

## Catálogo

Los números de entrega indican cuándo se incorporó cada práctica. En el [índice local](../INICIO.html), el botón **137 cuadernos Jupyter** muestra esta selección y permite filtrar por tiempo y tipo. Los trabajos centrados en automatización, procesos por lotes y pruebas de rendimiento conservan su formato original.

### Entrega 01

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-002 · El reproductor con hipo](RT-002.ipynb) | Python | Independiente | 35 min |
| [MP-002 · El pedido de reposición](MP-002.ipynb) | Python y Excel | Independiente | 2–3 h |

### Entrega 02

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-018 · El sensor se corrigió solo](RT-018.ipynb) | Python | Independiente | 45 min |
| [RT-021 · Los errores que se compensan](RT-021.ipynb) | Python | Independiente | 45 min |
| [RT-025 · ¿Volvió o compró dos butacas?](RT-025.ipynb) | Python | Independiente | 45 min |
| [MP-005 · Auditoría de cobros por contrato](MP-005.ipynb) | SQL y Python | Independiente | 3–4 h |
| [MP-006 · Un segundo pago no es un reintento](MP-006.ipynb) | Python y Power BI | Independiente | 2–3 h |
| [SE-003 · El tablero de las nueve](SE-003.ipynb) | Python y comunicación | Semiguiada | 60 min |

### Entrega 03

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-042 · Dos camiones, una promesa](RT-042.ipynb) | Python | Semiguiada | 45 min |
| [RT-046 · ¡Qué bueno verte otra vez!](RT-046.ipynb) | Python | Independiente | 40 min |
| [RT-050 · Dos alarmas y un solo reloj](RT-050.ipynb) | Python | Semiguiada | 65 min |
| [RT-058 · Apaga un sensor, ¿gana tiempo la fábrica?](RT-058.ipynb) | Python | Exploratoria | 70 min |
| [MP-008 · El club de junio](MP-008.ipynb) | Python y Power BI | Independiente | 2–3 h |

### Entrega 04

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-067 · La semana más corta de la tienda](RT-067.ipynb) | Python | Semiguiada | 30 min |
| [RT-071 · Cambió la rúbrica, ¿cambió la lista?](RT-071.ipynb) | Python | Independiente | 55 min |
| [RT-075 · El hotel sin una fila por noche](RT-075.ipynb) | Python | Semiguiada | 60 min |
| [RT-079 · El anuncio que conserva su crédito](RT-079.ipynb) | Python | Independiente | 60 min |
| [RT-083 · Dos audiencias en el mismo bolsillo](RT-083.ipynb) | Python | Independiente | 40 min |
| [RT-086 · Dos motivos para rechazar una fila](RT-086.ipynb) | Python | Guiada | 35 min |
| [MP-013 · Una compra, dos versiones del éxito](MP-013.ipynb) | Python y Excel | Exploratoria | 2–3 h |
| [SE-007 · La ceremonia de las cinco](SE-007.ipynb) | SQL o Python | Independiente | 60 min |

### Entrega 05

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-092 · Siete filas no siempre son siete paradas](RT-092.ipynb) | Python | Semiguiada | 40 min |
| [RT-096 · El botón del descuento](RT-096.ipynb) | Python | Guiada | 35 min |
| [RT-100 · ¿La alarma del 80 % sirve?](RT-100.ipynb) | Python | Independiente | 55 min |
| [RT-104 · Quita una pareja y vuelve a mirar](RT-104.ipynb) | Python | Independiente | 50 min |

### Entrega 06

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-114 · Un amigo invita y otro recibe](RT-114.ipynb) | Python | Independiente | 45 min |
| [RT-118 · El lunes que conocía el domingo](RT-118.ipynb) | Python | Semiguiada | 45 min |
| [RT-126 · ¿Vale la pena pagar por un pronóstico?](RT-126.ipynb) | Python | Semiguiada | 50 min |
| [MP-021 · Un método para cada familia](MP-021.ipynb) | Python y Excel | Independiente | 2–3 h |

### Entrega 07

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-142 · La cesta de seis títulos](RT-142.ipynb) | Python | Independiente | 45 min |
| [RT-150 · La dupla que dejó de funcionar](RT-150.ipynb) | Python | Independiente | 55 min |
| [RT-157 · El paquete devuelto a medias](RT-157.ipynb) | Python | Independiente | 35 min |
| [RT-158 · Tu primer cierre en PySpark](RT-158.ipynb) | PySpark | Guiada | 50 min |
| [MP-025 · Club de lectura con una sola vitrina](MP-025.ipynb) | Python y Excel | Exploratoria | 3–4 h |

### Entrega 08

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-162 · El robot que se necesitaba a sí mismo](RT-162.ipynb) | Python | Independiente | 55 min |
| [RT-166 · Cambiar de opinión también cuenta](RT-166.ipynb) | Python | Independiente | 40 min |
| [RT-170 · La fila que se detuvo en el encargo 59](RT-170.ipynb) | Python | Independiente | 50 min |
| [RT-174 · El plan que deja un cable libre](RT-174.ipynb) | Python | Exploratoria | 65 min |
| [RT-178 · La opinión de quienes guardaron silencio](RT-178.ipynb) | Python | Exploratoria | 40 min |
| [RT-181 · Un voto por visita en Spark](RT-181.ipynb) | PySpark | Guiada | 45 min |
| [RT-182 · Las salas envían su propio resumen](RT-182.ipynb) | PySpark | Semiguiada | 50 min |
| [MP-029 · Una revisión del diseño a mitad del pedido](MP-029.ipynb) | Python | Independiente | 2–3 h |

### Entrega 09

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-201 · ¿Qué podría pasar solo por el sorteo?](RT-201.ipynb) | Python y estadística | Guiada | 60 min |
| [RT-202 · El puente entre dos cierres](RT-202.ipynb) | Python | Independiente | 50 min |
| [RT-206 · Dos listas que nunca se cruzan](RT-206.ipynb) | PySpark o SQL | Independiente | 50 min |
| [MP-035 · Una auditoría con dos paradas](MP-035.ipynb) | Python y Excel | Independiente | 2–3 h |

### Entrega 10

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-208 · El lunes cambió la unidad](RT-208.ipynb) | Python | Guiada | 40 min |
| [RT-220 · Una alerta que duró tres horas](RT-220.ipynb) | Python | Exploratoria | 50 min |
| [RT-224 · El ramo recién llegado que debe salir primero](RT-224.ipynb) | Python | Exploratoria | 60 min |
| [RT-227 · ¿Más reservas o más por reserva?](RT-227.ipynb) | Python | Independiente | 55 min |
| [RT-228 · ¿Son siete filas o siete días?](RT-228.ipynb) | PySpark o SQL | Semiguiada | 55 min |
| [MP-037 · Una noche más en la cámara](MP-037.ipynb) | Python | Independiente | 2–3 h |
| [MP-039 · Un solo viaje de emergencia](MP-039.ipynb) | Python | Independiente | 2–3 h |
| [SE-018 · Sesenta minutos antes de actualizar el informe](SE-018.ipynb) | SQL o Python | Independiente | 60 min |

### Entrega 11

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-240 · Dos copias a la vez, con qué precauciones](RT-240.ipynb) | Azure Data Factory con simulación local en Python | Exploratoria | 45 min |
| [RT-242 · ¿Qué saldo mostraba cada cierre semanal?](RT-242.ipynb) | Python | Semiguiada | 55 min |
| [RT-253 · La curva de aceptación en dos implementaciones](RT-253.ipynb) | PySpark o SQL | Semiguiada | 55 min |
| [RT-255 · El mínimo de cero que ocultaba las pérdidas](RT-255.ipynb) | Python | Independiente | 50 min |
| [MP-043 · ¿Repetimos la promoción?](MP-043.ipynb) | Python | Semiguiada | 2–3 h |

### Entrega 12

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-258 · El reloj que dejó cuatro lecturas fuera](RT-258.ipynb) | Azure Data Factory y Python | Semiguiada | 50 min |
| [RT-260 · Mismo total, archivo equivocado](RT-260.ipynb) | Azure Data Factory y Python | Independiente | 40 min |
| [RT-267 · Diez kWh de margen](RT-267.ipynb) | Python | Exploratoria | 50 min |
| [RT-269 · Una sola versión antes del cruce](RT-269.ipynb) | PySpark o SQL | Semiguiada | 55 min |
| [RT-273 · ¿Y si llegaran las mismas consultas?](RT-273.ipynb) | Python | Independiente | 60 min |
| [RT-275 · El costo de responder dos veces](RT-275.ipynb) | Python | Semiguiada | 45 min |
| [RT-279 · La cola entre dos fotografías](RT-279.ipynb) | Python | Exploratoria | 60 min |
| [MP-045 · Tres contratos de energía y un solo presupuesto](MP-045.ipynb) | Python y Excel | Exploratoria | 2–3 h |
| [MP-046 · ¿Cuánto cambia la conclusión si cambia la mezcla?](MP-046.ipynb) | Python y Power BI | Independiente | 2–3 h |

### Entrega 13

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-281 · La copia en verde que no cuadra](RT-281.ipynb) | Azure Data Factory y Python | Semiguiada | 50 min |
| [RT-286 · Diez minutos para una sola fuente](RT-286.ipynb) | Azure Data Factory y Python | Exploratoria | 50 min |
| [RT-290 · Kilos o paquetes, ¿quién paga?](RT-290.ipynb) | Python | Exploratoria | 60 min |
| [RT-292 · Menos filas en tránsito](RT-292.ipynb) | PySpark | Semiguiada | 60 min |
| [RT-297 · Una muestra con la balanza inclinada](RT-297.ipynb) | Python | Semiguiada | 50 min |
| [RT-300 · Si faltara una semana](RT-300.ipynb) | Python | Exploratoria | 45 min |
| [RT-303 · Dos fallas escondidas en la tanda](RT-303.ipynb) | Python | Exploratoria | 55 min |
| [MP-050 · La tarifa que rescata 25 viajes](MP-050.ipynb) | Python y Excel | Independiente | 2–3 h |
| [MP-051 · La maleta del inspector](MP-051.ipynb) | Python y Power BI | Exploratoria | 3–4 h |

### Entrega 14

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-305 · La recaudación cambia el lunes](RT-305.ipynb) | Azure SQL Database, Power BI y Python | Semiguiada | 50 min |
| [RT-308 · ¿Basta con refrescar tres días?](RT-308.ipynb) | Azure SQL Database, Power BI y Python | Exploratoria | 55 min |
| [RT-313 · Pocas salas y muchos movimientos](RT-313.ipynb) | PySpark | Semiguiada | 60 min |
| [RT-316 · La última fila a cinco soles](RT-316.ipynb) | Python | Exploratoria | 50 min |
| [RT-320 · Hasta dónde llega la curva](RT-320.ipynb) | Python | Semiguiada | 60 min |
| [RT-324 · Vuelve a sortear las invitaciones](RT-324.ipynb) | Python | Exploratoria | 60 min |
| [RT-326 · El mes en que se paga la captación](RT-326.ipynb) | Python | Exploratoria | 50 min |
| [MP-055 · Dos cambios de cartelera por semana](MP-055.ipynb) | Python y Excel | Independiente | 2–3 h |
| [MP-056 · ¿Cambiaría la decisión si esperas seis meses?](MP-056.ipynb) | Python y Power BI | Exploratoria | 2–3 h |
| [MP-057 · Una alerta antes de la baja](MP-057.ipynb) | Python | Independiente | 2–3 h |

### Entrega 15

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-329 · La fila que inventó la expansión](RT-329.ipynb) | Azure Databricks · PySpark | Semiguiada | 55 min |
| [RT-334 · ¿Vale la pena dividir el lago en cuatro?](RT-334.ipynb) | Azure Data Lake Storage Gen2 y PySpark | Independiente | 55 min |
| [RT-336 · Un nulo puede esconderse detrás de otro fallo](RT-336.ipynb) | Python | Semiguiada | 40 min |
| [RT-338 · La bandeja gigante sí puede ser real](RT-338.ipynb) | Python | Independiente | 55 min |
| [RT-344 · Cuatro tasas para un solo titular](RT-344.ipynb) | Python | Semiguiada | 40 min |
| [RT-347 · El placebo de las primeras seis semanas](RT-347.ipynb) | Python | Independiente | 50 min |
| [RT-349 · El par que mueve la conclusión](RT-349.ipynb) | Python | Exploratoria | 55 min |
| [MP-059 · De la báscula al lote conciliado](MP-059.ipynb) | Azure Data Factory y Python | Independiente | 2–3 h |
| [MP-061 · Auditoría de una liquidación automática](MP-061.ipynb) | Python y Excel | Independiente | 2–3 h |
| [MP-063 · La inversión detrás de los recordatorios](MP-063.ipynb) | Python y Excel | Exploratoria | 3–4 h |

### Entrega 16

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-353 · Tu primera petición al taller](RT-353.ipynb) | Python · API REST | Semiguiada | 40 min |
| [RT-354 · Veinte páginas sin adivinar el cursor](RT-354.ipynb) | Python · API REST | Independiente | 50 min |
| [RT-355 · El servidor te pide un segundo](RT-355.ipynb) | Python · API REST | Semiguiada | 45 min |
| [RT-356 · Tres respuestas 200 que no merecen confianza](RT-356.ipynb) | Python · API REST | Exploratoria | 55 min |
| [RT-361 · El mismo taller con cuatro grafías](RT-361.ipynb) | Python | Semiguiada | 40 min |
| [RT-362 · El 5 de mayo no resuelve la ambigüedad](RT-362.ipynb) | Python | Independiente | 45 min |
| [RT-363 · Una orden en tres colas](RT-363.ipynb) | Python | Independiente | 50 min |
| [RT-369 · La lista de cobro que se arma sola](RT-369.ipynb) | Python | Exploratoria | 45 min |
| [MP-065 · Una API, dos salidas y un cierre recuperable](MP-065.ipynb) | Python · API REST y SQLite | Independiente | 3–4 h |
| [MP-067 · Pruebas que viajan con la limpieza](MP-067.ipynb) | Python | Independiente | 2–3 h |

### Entrega 17

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-380 · Una flecha de vuelta rompe el cierre](RT-380.ipynb) | Python | Semiguiada | 50 min |
| [RT-384 · Un céntimo multiplicado por toda la caja](RT-384.ipynb) | PySpark | Semiguiada | 50 min |
| [RT-388 · El contador que sube y baja](RT-388.ipynb) | Python | Independiente | 55 min |
| [RT-390 · ¿Cabe una hora de ensayo?](RT-390.ipynb) | Python | Semiguiada | 45 min |
| [RT-394 · ¿Cuántos subtítulos correctos acabamos revisando?](RT-394.ipynb) | Python | Guiada | 40 min |
| [RT-395 · Decide antes de ver el segundo lote](RT-395.ipynb) | Python | Independiente | 55 min |
| [RT-397 · El orden que ahorra dinero y deja pasar más errores](RT-397.ipynb) | Python | Exploratoria | 55 min |
| [RT-401 · El cambio de idiomas explica solo una parte](RT-401.ipynb) | Python | Exploratoria | 60 min |
| [MP-074 · Salvar el máximo de ensayos](MP-074.ipynb) | Python y Excel | Exploratoria | 3–4 h |
| [MP-075 · El presupuesto que caduca al llegar el siguiente lote](MP-075.ipynb) | Python | Independiente | 3–4 h |

### Entrega 18

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-404 · El informe del viernes que cambió el lunes](RT-404.ipynb) | Python | Independiente | 50 min |
| [RT-408 · ¿Conviene mover la tabla grande?](RT-408.ipynb) | PySpark | Semiguiada | 50 min |
| [RT-414 · El costo de dormir en carretera](RT-414.ipynb) | Python | Exploratoria | 55 min |
| [RT-416 · La promesa de dos días](RT-416.ipynb) | Python | Independiente | 50 min |
| [RT-419 · Del envío al canje, sin perder personas](RT-419.ipynb) | Python | Semiguiada | 45 min |
| [RT-422 · ¿Y si el sorteo hubiera salido distinto?](RT-422.ipynb) | Python | Semiguiada | 60 min |
| [RT-423 · Un resultado positivo con margen de duda](RT-423.ipynb) | Python | Exploratoria | 60 min |
| [RT-426 · Elige canales con un presupuesto cerrado](RT-426.ipynb) | Python | Exploratoria | 55 min |
| [MP-079 · Rediseña las reservas mínimas](MP-079.ipynb) | Python y Excel | Exploratoria | 3–4 h |
| [MP-081 · El ensayo que resiste una segunda lectura](MP-081.ipynb) | Python | Exploratoria | 3–4 h |

### Entrega 19

| Práctica | Herramientas | Modalidad | Duración |
|---|---|---|---|
| [RT-428 · El abono que volvió tres veces](RT-428.ipynb) | Python | Semiguiada | 45 min |
| [RT-433 · ¿Siguieron pagando o simplemente volvieron?](RT-433.ipynb) | Python | Independiente | 50 min |
| [RT-436 · ¿Se puede servir lo que hoy se desecha?](RT-436.ipynb) | Python | Exploratoria | 45 min |
| [RT-444 · Cuánto tarda en volver la inversión](RT-444.ipynb) | Python | Semiguiada | 50 min |
| [RT-447 · ¿Cuánta incertidumbre tiene el margen medio?](RT-447.ipynb) | Python y estadística | Semiguiada | 55 min |
| [RT-451 · El pronóstico que se copiaba la respuesta](RT-451.ipynb) | Python | Independiente | 60 min |
| [RT-454 · Promociones en días que ya eran fuertes](RT-454.ipynb) | Python y estadística | Exploratoria | 60 min |
| [RT-455 · Del CSV al resumen semanal en Spark](RT-455.ipynb) | PySpark · Parquet | Semiguiada | 60 min |
| [MP-087 · Retención con una población comparable](MP-087.ipynb) | Python | Exploratoria | 2–3 h |
| [MP-090 · Un pronóstico que sí se puede costear](MP-090.ipynb) | Python | Exploratoria | 2–3 h |

[Volver a la biblioteca](../README.md) · [Guía de práctica](../guia/EMPIEZA.md)
