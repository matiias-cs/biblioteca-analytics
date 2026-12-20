# Muelle · ¿Ya podemos publicar?

> **Habilidad nueva · Azure intermedio.** Ingeniería y arquitectura de datos para analistas.

Un informe diario depende de Rutas, Bultos y Peajes. Alguien acaba de enviarte las tres carpetas de los días 6, 7 y 8. Tu primera misión consiste en decidir si el hecho de ver los archivos hoy demuestra que el informe salió a tiempo.

| Si tienes… | Prueba |
|---|---|
| 40 minutos | [RT-280 · Inventario](../../practicas/RT-280.md) |
| Un cuaderno abierto | [RT-281 · Falsos éxitos](../../practicas/RT-281.md) o [RT-286 · Reducir esperas](../../practicas/RT-286.md) |
| Una hora | [SE-023 · Incidente en tres rondas](../../practicas/SE-023.md) |
| Una tarde | [MP-048 · Orquestación](../../practicas/MP-048.md) o [MP-049 · Almacén dimensional](../../practicas/MP-049.md) |

## Ensayo local

Extrae todo el ZIP. Desde la carpeta de `INICIO.html`, ejecuta el [simulador](simular.py) con Python 3. Solo necesita la biblioteca estándar y los archivos de la entrega. No modifica la entrada.

```bash
python azure/13/simular.py --dia 7 --caso normal
python azure/13/simular.py --dia 8 --caso ausente
python azure/13/simular.py --dia 8 --caso huerfano
python azure/13/simular.py --dia 8 --caso normal
```

Prueba también `corto`, `importe` y `duplicado`. Antes de cada ensayo, predice qué control fallará. Un rechazo previsto devuelve código de salida 1 y muestra RETENER. Un lote apto devuelve 0. El simulador reproduce validaciones de archivos. La publicación histórica se estudia aparte, con [intentos_mu.csv](../../datos/csv_13/intentos_mu.csv).

### Qué hay en las carpetas

| Día | Archivos originales para repetir la carga |
|---|---|
| 6 | [Rutas](entrada/dia=06/Rutas.csv) · [Bultos](entrada/dia=06/Bultos.csv) · [Peajes](entrada/dia=06/Peajes.csv) |
| 7 | [Rutas](entrada/dia=07/Rutas.csv) · [Bultos](entrada/dia=07/Bultos.csv) · [Peajes](entrada/dia=07/Peajes.csv) |
| 8 | [Rutas](entrada/dia=08/Rutas.csv) · [Bultos](entrada/dia=08/Bultos.csv) · [Peajes](entrada/dia=08/Peajes.csv) |

El [contrato](../../datos/csv_13/contrato_mu.csv) fija filas e importe por fuente. Los nueve archivos contienen particiones de las tres tablas operativas completas. No los anexes a esas tablas. Cuenta cada fila sin la cabecera y suma en céntimos.

## Ensayo opcional con recursos de Azure

Usa un entorno de práctica autorizado, revisa el presupuesto antes de crear recursos y deja desactivados los desencadenadores programados. La entrega incluye datos y código de referencia. El diseño del flujo forma parte del ejercicio.

1. **Almacena la entrada.** En un contenedor de Azure Data Lake Storage Gen2 conserva las rutas `entrada/dia=06/Rutas.csv` y equivalentes. Crea conexiones de Data Factory a ADLS Gen2 y Azure SQL Database. Usa una identidad administrada autorizada con lectura del origen y solo los permisos necesarios en el destino. Evita guardar claves en archivos del repositorio.
2. **Prepara la base.** Conéctate directamente a una base vacía de práctica con esquema predeterminado `dbo`. Ejecuta una sola vez la [carga T-SQL del grupo 13](../../datos/carga_13_sqlserver.sql). Para consultas locales también tienes la [carga de PostgreSQL](../../datos/carga_13_postgresql.sql). Usa tablas de preparación separadas para las copias de ensayo. Conserva en ellas el día, el identificador de ejecución y las columnas del CSV. Las tablas `lab_` sirven de referencia.
3. **Parametriza la lectura.** Define un parámetro de texto `dia` con dos dígitos. Para ensayar usa `07`. Con Lookup consulta el contrato de ese día y desactiva la opción de devolver solo la primera fila. En ForEach usa `@activity('Contrato').output.value` si la actividad se llama Contrato. Empieza en modo secuencial. La ruta relativa de cada archivo puede construirse con `@concat('entrada/dia=', pipeline().parameters.dia, '/', item().fuente, '.csv')`.
4. **Valida antes de publicar.** Usa Get Metadata con el campo `exists` y una condición If para distinguir archivo presente y ausente. Configura la copia con cabecera y separador coma. Como los tres esquemas son diferentes, define un destino por fuente. Registra la fuente ausente o el error de copia. Contrasta filas e importe de cada destino con el contrato. Comprueba que las claves sean únicas y que cada bulto y peaje pertenezca a una ruta del mismo día y ejecución.
5. **Ensaya una recuperación.** Conserva el último lote visible si hay fallos. Cuando las tres validaciones de una misma ejecución pasen, expón el lote completo en una sola transacción. Para practicar solo la protección contra repeticiones, [publicar.sql](publicar.sql) crea una tabla de marcadores y consulta el historial fijo. Ejecuta la preparación una vez y prueba la sección de ejecución con los días 7, 7 y 8. Ese script no publica las tablas de preparación ni consume el simulador.
6. **Mide y cierra.** Compara filas leídas y escritas con el resultado de las validaciones en SQL. Anota inicio, fin, identificador de ejecución y motivo de rechazo. Al terminar, detén las pruebas y retira únicamente los recursos temporales que creaste para el laboratorio.

**Prueba de entrega.** Tu bitácora debe permitir responder qué día veía Finanzas, qué evidencia autorizó el cambio y cómo comprobaste que reintentar dejó el mismo resultado. Separa el momento de la recuperación del cierre original.

## Documentación de Microsoft

[Get Metadata](https://learn.microsoft.com/en-us/azure/data-factory/control-flow-get-metadata-activity) · [ForEach](https://learn.microsoft.com/en-us/azure/data-factory/control-flow-for-each-activity) · [Lookup](https://learn.microsoft.com/en-us/azure/data-factory/control-flow-lookup-activity) · [Supervisión de la copia](https://learn.microsoft.com/en-us/azure/data-factory/copy-activity-monitoring) · [If Condition](https://learn.microsoft.com/en-us/azure/data-factory/control-flow-if-condition-activity) · [Conexión a ADLS Gen2](https://learn.microsoft.com/en-us/azure/data-factory/connector-azure-data-lake-storage) · [Conexión a Azure SQL](https://learn.microsoft.com/en-us/azure/data-factory/connector-azure-sql-database)

[Entrega 13](../../guia/ENTREGA_13.md) · [Ruta de ingeniería](../../guia/INGENIERIA_Y_ARQUITECTURA.md)
