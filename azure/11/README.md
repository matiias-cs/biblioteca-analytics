# Azure para analistas · De la carpeta al informe

**Entrega 11 · 12 prácticas · 2 de base, 3 de transición y 7 intermedias**

Tu equipo recibe cajas reutilizables. Los socios de Relevo devuelven las cajas en varias entregas. El tablero necesita distinguir una devolución tardía de un archivo incompleto. En este laboratorio trabajarás con cuatro archivos semanales, una copia consolidada de referencia y una bitácora ficticia.

## ¿En qué nivel empiezo?

Estos niveles sirven para organizar la práctica. Cada uno describe lo que deberías poder demostrar. No corresponden a certificaciones.

| Si ya puedes… | Empieza por… | Qué debes poder enseñar al terminar |
|---|---|---|
| Leer un CSV y consultar una tabla | **Base** · [RT-232](../../practicas/RT-232.md) y [RT-233](../../practicas/RT-233.md) | Una ruta de archivo, la clave de cada fila y un catálogo con las cuatro semanas. |
| Distinguir archivo, conexión y tabla | **Transición** · [RT-234](../../practicas/RT-234.md), [RT-235](../../practicas/RT-235.md) y [EN-021](../../practicas/EN-021.md) | Una copia con campos mapeados, una lectura de la bitácora y una explicación del flujo sin mirar apuntes. |
| Copiar una semana y justificar sus totales | **Intermedio** · [RT-236](../../practicas/RT-236.md) a [RT-240](../../practicas/RT-240.md) | Una carga parametrizada, una prueba de reintento, una consulta medida y una decisión de publicación basada en evidencia. |
| Resolver las tres pruebas anteriores | **Integración intermedia** · [MP-040](../../practicas/MP-040.md) y [SE-020](../../practicas/SE-020.md) | Una ejecución reproducible y una explicación de qué informe sigue disponible cuando la copia falla. |

**Primera hora sugerida.** Trabaja 40 minutos en RT-232 y dedica 20 a explicar lo que hiciste en EN-021. Para comprobar tu progreso, intenta reconstruir la semana 3 sin consultar la solución y explica por qué una copia con todas las filas aún podría estar mal.

## Tres servicios, tres decisiones

- **Azure Data Lake Storage Gen2 (ADLS Gen2)** conserva los archivos en el almacenamiento de Azure. El contenedor, también llamado sistema de archivos en este contexto, contiene directorios y archivos. Elige qué período representa cada ruta.
- **Azure Data Factory (ADF)** coordina las actividades. Un servicio vinculado define la conexión. Un conjunto de datos señala el archivo o la tabla. Una canalización ordena las acciones y sus dependencias. Decide qué copiar y qué hacer si falla.
- **Azure SQL Database** recibe el detalle temporal y conserva la referencia de la versión publicada. Decide qué debe ver el informe. Power BI puede usar el resultado de la consulta final.

## Opción local · Sin cuenta ni servicios

Desde la raíz de la biblioteca ejecuta con Python 3 el [simulador](simular.py). No requiere instalar paquetes adicionales. Usa SQLite en memoria, modifica únicamente copias de las filas y empieza cada ejecución con una versión correcta de referencia.

```bash
python azure/11/simular.py --caso correcto
python azure/11/simular.py --caso corto
python azure/11/simular.py --caso intercambio
python azure/11/simular.py --caso todos
```

Los mensajes de diagnóstico salen por la salida de error y la tabla por la salida estándar. Para guardar solo la tabla usa `python azure/11/simular.py --caso todos > mi_control.csv`. El archivo de salida se crea en la carpeta desde donde ejecutas el comando. Escoge un nombre libre. Cada fallo se introduce sobre la copia de prueba. La tabla que se imprime al final es la **versión visible**, que puede ser la anterior.

| Caso | Cambio introducido | Pregunta de control |
|---|---|---|
| `correcto` | Una ejecución nueva con los mismos archivos | ¿Por qué no se duplica el informe? |
| `ausente` | Falta una carpeta | ¿Qué sigue viendo el lector? |
| `corto` | Se omite el retorno 189 | ¿Qué diferencia hay entre filas y unidades? |
| `duplicado` | Se repite una clave en la semana 4 | ¿Dónde se detiene una segunda inserción accidental? |
| `intercambio` | Se intercambian los giros de dos retornos | ¿Qué total sigue cuadrando aunque cambie el destino? |
| `carpeta` | Se etiqueta la semana 2 como 1 | ¿Concuerda la fecha con la partición? |
| `interrupcion` | Se interrumpe la confirmación | ¿Qué se revierte y qué queda en preparación? |

Esta opción reproduce las reglas de negocio y los controles de la carga. La configuración de conexiones, los permisos y las mediciones de Azure se comprueban únicamente si usas los servicios.

## Opción Azure · Una canalización de práctica

Usa únicamente un entorno de práctica autorizado. La ejecución puede generar cargos. Comprueba los costos de tus recursos antes de iniciar. Los archivos son ficticios. Mantén las credenciales fuera del repositorio. No hace falta habilitar acceso público a los archivos.

### 1. Preparar las fuentes y el destino

En un contenedor privado de ADLS Gen2 copia estos cuatro archivos conservando la ruta desde `entrada`. Puedes añadir un prefijo propio si también lo añades al parámetro de carpeta.

| Semana | Ruta dentro del contenedor |
|---|---|
| 1 | [entrada/semana=01/retornos.csv](entrada/semana=01/retornos.csv) |
| 2 | [entrada/semana=02/retornos.csv](entrada/semana=02/retornos.csv) |
| 3 | [entrada/semana=03/retornos.csv](entrada/semana=03/retornos.csv) |
| 4 | [entrada/semana=04/retornos.csv](entrada/semana=04/retornos.csv) |

En una base vacía de práctica de Azure SQL Database usa la [carga T-SQL del grupo 11](../../datos/carga_11_sqlserver.sql) una sola vez. El laboratorio supone el esquema `dbo`. Revisa que existan `dbo.lab_control_lago` y `dbo.lab_retornos`. Ejecuta [01_recibir.sql](01_recibir.sql) una sola vez para crear dos tablas nuevas. La tabla consolidada `lab_retornos` es la respuesta de control del ejercicio. El destino de Copy es exclusivamente `dbo.az11_etapa`.

Configura dos servicios vinculados en ADF, uno para ADLS Gen2 y otro para Azure SQL Database. Aprovecha la identidad administrada si ya está habilitada y autorizada. Para el ejercicio, la identidad que ejecuta el flujo debe poder leer los archivos, consultar las tablas de control, insertar y consultar la etapa, y actualizar la fila de publicación. El alta de objetos se realiza por separado. Comprueba las conexiones con un recurso de prueba. No anotes secretos en los resultados.

### 2. Leer el catálogo

Agrega una actividad Lookup llamada `Catalogo` con el servicio de Azure SQL y esta consulta. Desactiva **First row only** para obtener una colección en `output.value`.

```sql
SELECT semana, carpeta, filas, aptas, rotas
FROM dbo.lab_control_lago
ORDER BY semana;
```

Agrega ForEach después del éxito de Catalogo. Usa `@activity('Catalogo').output.value` en **Items**. Para el primer ensayo activa el modo secuencial. El catálogo contiene únicamente metadatos. Las filas de los retornos viajan mediante Copy.

### 3. Copiar cada archivo

Dentro de ForEach, configura una actividad Copy. El origen es un conjunto de datos DelimitedText de ADLS Gen2 con un parámetro de texto `carpeta`. Usa coma, UTF-8, primera fila de encabezado y el nombre fijo `retornos.csv`. Desactiva la búsqueda recursiva para este ejercicio.

| Dónde escribirlo | Valor dinámico o literal |
|---|---|
| Valor del parámetro de origen en Copy | `@item().carpeta` |
| Directorio del conjunto de datos | `@concat('entrada/',dataset().carpeta)` |
| Columna adicional en el origen llamada `corrida` | `@pipeline().RunId` |
| Columna adicional en el origen llamada `semana` | `@item().semana` |
| Tabla de destino existente | `dbo.az11_etapa` |
| Comportamiento de escritura | Inserción en la tabla existente |

Mapea por nombre `id_retorno`, `id_giro`, `dia_regreso`, `aptas`, `rotas`, `corrida` y `semana`. Comprueba la conversión de los cinco campos del archivo a enteros. Conserva `corrida` como texto y `semana` como entero. No omitas filas incompatibles. Deja los reintentos automáticos de Copy en cero para este ensayo. Si hubo escritura parcial, inicia una ejecución completa nueva, con otro ID. Evita dos ejecuciones simultáneas del flujo.

### 4. Publicar una sola versión

Fuera del bucle añade una actividad Script conectada **solo al éxito de todo ForEach**. Usa Azure SQL, un bloque NonQuery y el contenido de [02_publicar.sql](02_publicar.sql). Crea el parámetro de entrada `corrida` de tipo String con valor dinámico `@pipeline().RunId`. Dentro del T-SQL se usa `@corrida`. No lo sustituyas por una cadena literal que contenga la expresión de ADF.

El script valida las cuatro semanas y compara el contenido en ambos sentidos contra la referencia del ejercicio. Solo al final cambia la fila de `az11_actual`. La comparación completa es adecuada para este ensayo pequeño. Con una fuente nueva que no tuviera respuesta de referencia, pedirías al proveedor controles independientes por clave y cantidades.

### 5. Comprobar y repetir

Ejecuta [03_consultar.sql](03_consultar.sql) y guarda su salida. En el monitor contrasta las filas leídas y copiadas en cada actividad con el catálogo. Las métricas de filas corresponden a copias que interpretan el CSV como tabla. Prueba una segunda ejecución nueva sin modificar los archivos. La etapa contendrá dos versiones y el informe deberá representar una sola. Al iniciar la primera ejecución en la nube no hay versión previa aprobada.

Para probar fallos sin alterar el lago usa el simulador local. Conserva la evidencia de la ruta, el identificador de ejecución, las mediciones y el corte visible. Tras la práctica revisa qué recursos propios siguen activos y los costos asociados. Evita dejar disparadores de prueba programados.

## Documentación oficial opcional

- [Azure Data Lake Storage Gen2 y rutas](https://learn.microsoft.com/en-us/azure/data-factory/connector-azure-data-lake-storage) · [Texto delimitado](https://learn.microsoft.com/en-us/azure/data-factory/format-delimited-text)
- [Lookup](https://learn.microsoft.com/en-us/azure/data-factory/control-flow-lookup-activity) · [ForEach](https://learn.microsoft.com/en-us/azure/data-factory/control-flow-for-each-activity) · [Expresiones](https://learn.microsoft.com/en-us/azure/data-factory/control-flow-expression-language-functions)
- [Copy y columnas adicionales](https://learn.microsoft.com/en-us/azure/data-factory/copy-activity-overview) · [Monitor de copia](https://learn.microsoft.com/en-us/azure/data-factory/copy-activity-monitoring) · [Identificador de ejecución](https://learn.microsoft.com/en-us/azure/data-factory/control-flow-system-variables)
- [Conector de Azure SQL Database](https://learn.microsoft.com/en-us/azure/data-factory/connector-azure-sql-database) · [Actividad Script](https://learn.microsoft.com/en-us/azure/data-factory/transform-data-using-script)

[Entrega 11](../../guia/ENTREGA_11.md) · [Fundamentos de ingeniería y arquitectura](../../guia/INGENIERIA_Y_ARQUITECTURA.md) · [Índice](../../README.md)
