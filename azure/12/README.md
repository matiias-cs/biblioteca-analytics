# Solana · Azure para analistas

**Entrega 12 · 12 prácticas · Nivel básico a intermedio**

Una corrección de hoy puede cambiar la liquidación de hace cuatro semanas. Tu tarea es conservar la historia, comprobar lo que llegó y decidir cuándo puede verlo Finanzas. Puedes resolver todo el caso con los archivos locales. La variante en Azure es opcional y puede generar cargos.

## Elige tu punto de partida

| Si quieres practicar | Empieza con | Evidencia |
|---|---|---|
| Conexiones y permisos | [RT-256](../../practicas/RT-256.md) y [EN-023](../../practicas/EN-023.md) | Una prueba de identidad y el objeto exacto al que falta acceso |
| Organización del lago | [RT-257](../../practicas/RT-257.md) y [RT-263](../../practicas/RT-263.md) | Inventario por lote y estimación de espacio |
| Cargas incrementales | [RT-258](../../practicas/RT-258.md) y [RT-260](../../practicas/RT-260.md) | Una marca reproducible y un intento que sabes rechazar |
| Capa de consumo | [RT-259](../../practicas/RT-259.md), [RT-261](../../practicas/RT-261.md) y [RT-264](../../practicas/RT-264.md) | Vista final, correcciones por semana y medida de último cierre |
| Control de acceso | [RT-262](../../practicas/RT-262.md) | Diferencia entre acceso solicitado y efectivo |
| Integración y recuperación | [MP-044](../../practicas/MP-044.md) y [SE-022](../../practicas/SE-022.md) | Un fallo controlado y una repetición que no duplica pagos |

## Opción local

Abre las cinco particiones [01](entrada/lote=01/registro_sol.csv), [02](entrada/lote=02/registro_sol.csv), [03](entrada/lote=03/registro_sol.csv), [04](entrada/lote=04/registro_sol.csv) y [05](entrada/lote=05/registro_sol.csv). El archivo [registro_sol.csv](../../datos/csv_12/registro_sol.csv) ya reúne las cinco. Para practicar con SQL local elige la [carga PostgreSQL](../../datos/carga_12_postgresql.sql) o la [carga T-SQL](../../datos/carga_12_sqlserver.sql) en una base de práctica.

Primero diseña tus controles. Después, desde la carpeta principal, contrasta tu resultado con el [simulador](simular.py). Utiliza Python sin paquetes adicionales. Cada invocación comienza con el historial vacío. Los archivos quedan intactos.

```bash
python azure/12/simular.py --caso normal
python azure/12/simular.py --caso corto
python azure/12/simular.py --caso sustitucion
python azure/12/simular.py --caso interrupcion
```

Para contrastar la bitácora completa de SE-022 después de tu intento, ejecuta `python azure/12/simular.py --caso turno`. Verás una tabla con los cinco estados y los mismos encabezados que admite el verificador.

En los tres ensayos de fallo se mantiene la cuarta foto, se reintenta con la entrada válida y se repite el quinto lote. Para ensayar un salto, abre una terminal en `azure/12` y ejecuta `python -c "from simular import Publicacion, archivo; Publicacion().procesar(2, archivo(2))"`. Debe rechazarlo porque aún falta el primer lote.

El simulador representa el control de versiones en memoria. Los permisos son datos ficticios. La ejecución local no crea servicios ni emula su autenticación, latencia o facturación.

## Opción con Azure SQL Database

1. Usa una base de ensayo vacía o una que aún no tenga tablas del grupo 12. En el editor conecta directamente a esa base. Si ves el error 40508 al intentar cambiar de base con `USE`, abre una conexión a la base de destino. El [diagnóstico](01_contexto.sql) muestra la base y el usuario efectivos. Antes de instalar los objetos es normal que falte información sobre ellos.
2. Ejecuta una vez [la carga del grupo 12](../../datos/carga_12_sqlserver.sql) con un usuario autorizado cuyo esquema predeterminado sea `dbo`. El registro consolidado servirá como fuente de comparación. Después ejecuta [02_preparar.sql](02_preparar.sql) y [03_publicar.sql](03_publicar.sql) en ese orden. En el archivo 02, `GO` separa lotes para un editor como SSMS. Si tu cliente no lo reconoce, ejecuta cada bloque por separado.
3. Si ensayas todo en SQL, usa [04_ensayo.sql](04_ensayo.sql) una vez y después vuelve a ejecutarlo. En cada repetición habrá nuevos datos temporales de entrada con otro identificador de intento. El historial y el informe deben permanecer iguales. Si prefieres cargar desde Data Factory, empieza con el historial vacío tras el paso 2 y sigue la sección siguiente.
4. Comprueba la marca en `dbo.control_sol12` y el resultado en `dbo.resumen_sol12`. Alimenta la tarjeta de importe final con esa vista. Para el análisis histórico de RT-264 usa la tabla de cinco cortes de su solución.

## Opción con Data Factory y Data Lake Storage Gen2

- Conserva la estructura `entrada/lote=01/registro_sol.csv` a `entrada/lote=05/registro_sol.csv` en un contenedor de ensayo. Crea un conjunto de datos de texto delimitado en UTF-8, con coma y cabecera. Parametriza la carpeta. No mezcles la tabla consolidada con las particiones.
- Configura los servicios vinculados para el lago y la base de prueba con identidades autorizadas. Verifica por separado lectura en el lago, escritura en `dbo.entrada_sol12` y ejecución del procedimiento. Si compactas tareas en una única identidad, documenta qué accesos adicionales implica. La matriz de perfiles del CSV es un ejercicio de revisión, no un conjunto de roles instalados por los scripts.
- Para una primera prueba procesa un lote por ejecución. Crea el parámetro entero `lote` entre 1 y 5. Un parámetro de carpeta puede recibir `@concat('entrada/lote=0',string(pipeline().parameters.lote))`. Como nombre de archivo usa `registro_sol.csv`. En la copia agrega una columna de origen `intento` con `@pipeline().RunId`. Mapea las siete columnas originales y esta columna al destino. Usa inserción y deja desactivado el reintento automático de la copia en esta prueba. Relanza el pipeline para obtener un intento nuevo.
- Conecta una actividad de procedimiento almacenado a la salida correcta de la copia. Llama `dbo.publicar_sol12` con `lote` e `intento` del mismo intento. La copia, por sí sola, no autoriza actualizar el informe. El procedimiento controla continuidad, claves y totales en una transacción. Si falla, investiga el intento y conserva el último informe. Para este diseño, procesa lotes consecutivos sin solaparlos.
- Como ampliación de RT-258, usa una consulta a `control_sol12` para recuperar el último ID confirmado y otra a `catalogo_sol` para localizar el siguiente rango. Si no hay rango nuevo, termina sin copiar. Si la fuente fuera la tabla SQL consolidada, extrae `id_evento > marca_anterior AND id_evento <= limite_nuevo`. En los archivos de este laboratorio, el rango selecciona la carpeta del lote.
- Guarda evidencia de filas leídas y escritas, rango de ID, identificador de intento y pago confirmado. Para practicar un fallo, altera una copia local del quinto archivo y úsala en un intento aislado. Conserva la entrada válida para recuperarte. Al terminar, revisa los recursos de práctica y los costos. No incluyas contraseñas, claves ni cadenas de conexión en el repositorio.

**Alcance de la prueba** · El catálogo detecta huecos de ID, copias adicionales y errores en las sumas. Para detectar un intercambio de valores entre claves válidas en una primera carga se requiere otra fuente de control o una comparación por registro. En una repetición el historial ya confirmado permite esa comparación. Este ejercicio usa un flujo único y lotes cerrados.

## Documentación de Microsoft

[Conexión a la base correcta](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/use-transact-sql?view=sql-server-ver17) · [Identidades de Azure SQL](https://learn.microsoft.com/en-us/azure/azure-sql/database/logins-create-manage?view=azuresql) · [Permisos efectivos](https://learn.microsoft.com/en-us/sql/t-sql/functions/has-perms-by-name-transact-sql?view=sql-server-ver17) · [Acceso al lago](https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-access-control-model) · [Conector de Azure SQL](https://learn.microsoft.com/en-us/azure/data-factory/connector-azure-sql-database) · [Lookup](https://learn.microsoft.com/en-us/azure/data-factory/control-flow-lookup-activity) · [Ingesta incremental](https://learn.microsoft.com/en-us/azure/data-factory/tutorial-incremental-copy-portal)

[Entrega 12](../../guia/ENTREGA_12.md) · [Biblioteca](../../README.md)
