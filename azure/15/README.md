# Racimo · De la báscula a la liquidación

> **Habilidad nueva · Azure intermedio · Introducción a Delta Lake y JSON anidado**

Cada semana se recibe un archivo con una línea JSON por envío. La lista `bandejas` puede estar vacía. Dos lecturas con la misma etiqueta deben seguir siendo auditables. El objetivo es decidir cuándo se puede publicar el cierre.

## Ruta sin cuenta de Azure

1. Extrae el ZIP completo y abre una terminal en la carpeta que contiene INICIO.html. Para el simulador solo necesitas Python 3. Abre [lote 1](entrada/lote=01/envios.jsonl), [lote 2](entrada/lote=02/envios.jsonl), [lote 3](entrada/lote=03/envios.jsonl) y [lote 4](entrada/lote=04/envios.jsonl) en un editor. Predice qué cambia si llega dos veces el segundo.
2. Ejecuta cada escenario de forma independiente. La bitácora se imprime como CSV y el diagnóstico se envía por separado. Puedes guardar la bitácora añadiendo `> bitacora.csv` al comando que quieras observar.
3. Contrasta las claves del resultado con [cabeceras](../../datos/csv_15/envios_ra.csv) y [bandejas](../../datos/csv_15/bandejas_ra.csv). Para reproducir todo el detalle usa [MP-059](../../practicas/MP-059.md). Para consultas elige [PostgreSQL](../../datos/carga_15_postgresql.sql) o [SQL Server](../../datos/carga_15_sqlserver.sql) y una base de práctica. Las cargas se ejecutan una vez.

```bash
python azure/15/simular.py normal
python azure/15/simular.py reenvio
python azure/15/simular.py ausente
python azure/15/simular.py conflicto
```

| Escenario | Qué poner a prueba |
|---|---|
| normal | Cuenta líneas, listas vacías y elementos reales. |
| reenvio | Compara el número de intentos con el de altas. |
| ausente | Distingue el último lote recibido del último corte continuo. |
| conflicto | Una lectura cambia en memoria. El programa se detiene con código 2 de forma intencional. |

El [simulador](simular.py) comienza vacío en cada ejecución. Cada archivo debe tener 84 envíos únicos. La columna `huella` identifica el contenido en bytes. Un cambio de formato también dispara revisión. `vacios` y `bandejas` cuentan solo las altas de ese intento. Este modelo simplificado ensaya recepción secuencial. No guarda un registro permanente, no ordena transferencias ni reproduce el motor de Azure.

## Ruta opcional en Azure

Usa recursos de práctica con permisos limitados. Revisa los costes antes de iniciar cómputo. El ejercicio se completa también en local.

1. **Llegada a ADLS Gen2.** Usa un contenedor de práctica. Sube las cuatro carpetas a `origen/`. Configura en Data Factory una conexión con identidad administrada y permisos de lectura en el origen y escritura en el destino de práctica. Conserva el original sin transformar y separa `bronce/`, `plata/` y `oro/`.
2. **Copia parametrizada.** Crea un parámetro de texto `lote` con dos dígitos. Usa un conjunto de datos binario con parámetro de carpeta y el fichero `envios.jsonl`. Desde la actividad de copia pasa la carpeta con `@concat('origen/lote=',pipeline().parameters.lote)`. En destino conserva cada intento en una carpeta nueva usando `@concat('bronce/lote=',pipeline().parameters.lote,'/intento=',pipeline().RunId)`. Deja un solo escritor para la prueba. Verifica en Monitor el resultado y la ruta, y comprueba las claves por separado.
3. **Control de recepción.** Registra lote, identificador de ejecución, ruta, huella, recuentos y estado. Calcula la huella sobre el archivo original completo. Para esta práctica pequeña puedes descargar la copia y compararla con la del simulador. Si un intento anterior quedó pendiente, concilia el destino antes de reanudar. Aísla un cambio inesperado sin reemplazar el original. Bloquea la publicación si faltan lotes o hay conflictos sin resolver.
4. **Transformación.** El JSON tiene un objeto por línea. Separa la cabecera del detalle antes de expandir. En Spark la posición del primer elemento es cero. Para obtener la clave del CSV suma uno y descarta únicamente las filas sintéticas con posición nula. Conserva los motivos de rechazo y los originales. Compara los controles de [RT-329](../../practicas/RT-329.md) y [RT-332](../../practicas/RT-332.md).
5. **Consumo.** Publica a nivel de envío y resume por finca. Puedes usar las tablas de práctica de Azure SQL y la consulta de [MP-060](../../practicas/MP-060.md) como control independiente. Compara cantidades y saldos antes de actualizar el informe. Cuando termines, detén el cómputo de práctica y revisa los recursos que hayas creado.

## Primera prueba con Delta Lake

En un cuaderno de Azure Databricks conectado a un esquema de prueba vacío, usa la ruta autorizada de un único archivo ya comprobado. Si sigues la ruta local, lee los comandos como ejercicio de diseño y ensaya las decisiones con el simulador. No ejecutes este SQL en PostgreSQL ni en Azure SQL.

```python
ruta = "ruta_autorizada_del_archivo_envios.jsonl"
lote_esperado = 1
esquema = "id_envio INT, dia INT, id_finca INT, lote INT"
cab = spark.read.schema(esquema).option("mode", "FAILFAST").json(ruta)
assert {fila.lote for fila in cab.select("lote").distinct().collect()} == {lote_esperado}
cab.createOrReplaceTempView("cabeceras_lote")
```

Abre [delta.sql](delta.sql) y ejecuta sus bloques en celdas SQL de la misma sesión. Tras validar las claves, carga dos veces la misma entrada y compara recuentos e historial. Después cambia la ruta y el lote esperado para el segundo archivo. La plantilla solo inserta cabeceras nuevas. Un cambio dentro de la lista requiere comprobar la huella completa antes del MERGE. Los controles previos y la escritura son operaciones separadas. Esta prueba presupone un escritor.

## Referencias opcionales

[JSON en Data Factory](https://learn.microsoft.com/en-us/azure/data-factory/format-json) · [Conexión a ADLS Gen2](https://learn.microsoft.com/en-us/azure/data-factory/connector-azure-data-lake-storage) · [MERGE](https://learn.microsoft.com/en-us/azure/databricks/delta/merge) · [Historial Delta](https://learn.microsoft.com/en-us/azure/databricks/delta/history) · [Arquitectura medallón](https://learn.microsoft.com/en-us/azure/databricks/lakehouse/medallion) · [Expansión con posición](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.posexplode_outer.html)

[Entrega 15](../../guia/ENTREGA_15.md) · [Volver a la biblioteca](../../README.md)
