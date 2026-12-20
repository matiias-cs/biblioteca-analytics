# Butaca · De Azure SQL al tablero

> **Habilidad nueva · Azure intermedio.** Conexión de Power BI, preparación de consultas, actualización y trazabilidad.

El cine quiere saber cuánto ganó el mes pasado. La respuesta depende del día al que asignas cada operación y de la última carga que realmente leyó el tablero. Puedes resolver todos los retos en local. El montaje en Azure es opcional.

| Tu objetivo | Empieza aquí |
|---|---|
| Entender qué contiene un PBIDS | [RT-304](../../practicas/RT-304.md) y [EN-029](../../practicas/EN-029.md) |
| Conciliar dos cierres | [RT-305](../../practicas/RT-305.md) y [RT-306](../../practicas/RT-306.md) |
| Evaluar los modos y el filtro en origen | [RT-307](../../practicas/RT-307.md) y [RT-309](../../practicas/RT-309.md) |
| Simular cargas en el lago | [RT-310](../../practicas/RT-310.md) y [MP-054](../../practicas/MP-054.md) |
| Diseñar el modelo de datos | [RT-311](../../practicas/RT-311.md) y [MP-053](../../practicas/MP-053.md) |
| Poner a prueba una política de refresco | [RT-308](../../practicas/RT-308.md) y [SE-024](../../practicas/SE-024.md) |

## 1. Lee la conexión antes de abrirla

Abre [butaca.pbids](butaca.pbids) con un editor de texto. Es una plantilla sin secretos. El dominio `butaca.invalid` es ficticio. La conexión describe protocolo, servidor y base. Las tablas, las credenciales, las medidas y el diseño del informe se configuran aparte.

Para trabajar **sin Azure**, importa [salas_bu.csv](../../datos/csv_14/salas_bu.csv), [funciones_bu.csv](../../datos/csv_14/funciones_bu.csv) y [mov_bu.csv](../../datos/csv_14/mov_bu.csv) en Power BI o Excel. Usa [medicion_bu.csv](../../datos/csv_14/medicion_bu.csv) para los escenarios de velocidad. Sus datos son simulados. Para estudiar SQL puedes usar la [carga de PostgreSQL](../../datos/carga_14_postgresql.sql) o [T-SQL](../../datos/carga_14_sqlserver.sql) en una base de ensayo vacía.

## 2. Ensaya la recepción sin conexión

Los archivos [01](entrada/semana=01/mov_bu.csv), [02](entrada/semana=02/mov_bu.csv), [03](entrada/semana=03/mov_bu.csv), [04](entrada/semana=04/mov_bu.csv) y [05](entrada/semana=05/mov_bu.csv) son particiones de la misma tabla por **semana de carga**. Si ya tienes el archivo completo, usa las particiones únicamente para los ensayos. Sumarlos todos duplicaría los movimientos.

Extrae el ZIP y desde la carpeta de `INICIO.html` ejecuta el [simulador](simular.py) con Python 3. Requiere solo la biblioteca estándar. Predice el resultado antes de ejecutar cada línea.

```bash
python azure/14/simular.py --caso normal --ventana 3
python azure/14/simular.py --caso normal --ventana 7
python azure/14/simular.py --caso reenvio
python azure/14/simular.py --caso ausente
python azure/14/simular.py --caso conflicto
```

La prueba `ausente` retira el tercer lote en memoria. La prueba `conflicto` altera el importe de un ID al reenviarlo. Ambas deben terminar con RETENER y código 1. En los demás casos el código esperado es 0. El simulador vuelve a construir las particiones de cada ventana en memoria. No escribe en los archivos. Para SE-024 reserva `python azure/14/simular.py --caso incidente` hasta terminar tu propio diagnóstico.

## 3. Conecta un entorno de ensayo opcional

1. Si cuentas con Azure SQL Database o SQL Server, abre una conexión directa a una base de práctica con esquema `dbo`. Carga el grupo 14 una vez. Ejecuta [vista.sql](vista.sql) como lote independiente. La vista proyecta en fecha y hora los dos días numéricos del ejercicio.
2. Edita **una copia** de `butaca.pbids` con el servidor y la base de prueba. Ábrela en Power BI Desktop y autentícate por el diálogo de conexión. No guardes contraseñas en el archivo. Selecciona las tablas o la vista. Para el ensayo de actualización usa Importación.
3. En Power Query crea los parámetros de texto `Servidor` y `BaseDatos` y los parámetros de tipo fecha y hora `RangeStart` y `RangeEnd`. Para la semana 4 usa el 22 y el 29 de enero de 2026, ambos a las 00:00. En una consulta en blanco pega [rango.pq](rango.pq) en el Editor avanzado. Cuenta las filas y compara el total con RT-309.
4. Revisa el paso de filtro y la consulta que llega al origen. Comprueba que la condición se ejecuta allí antes de atribuir una mejora al plegado. La plantilla incluye el inicio y excluye el fin. Prueba que una función del día 22 solo cae en una partición.
5. Si deseas comparar con DirectQuery, hazlo en una copia y mantén los mismos filtros y visuales. Registra varias repeticiones con el Analizador de rendimiento. Anota por separado tiempo de consulta, dibujo y antigüedad real de los movimientos visibles.

Los parámetros en Desktop permiten probar un rango. La política incremental se aplica tras publicar y actualizar el modelo en el servicio. La simulación usa fechas históricas fijas. Una ventana relativa a la fecha real de hoy podría dejar fuera toda la cartelera. Para este bloque basta la prueba local con sus cortes históricos.

## 4. Diseña la integración con el lago

En Azure Data Lake Storage Gen2 conserva las cinco rutas de entrada. En Data Factory prepara un parámetro de texto `semana` con dos dígitos. La ruta de carpeta se puede componer con `@concat('entrada/semana=', pipeline().parameters.semana)`. Copia el archivo `mov_bu.csv` a un área de preparación separada en Azure SQL. Registra semana de llegada e identificador de ejecución.

Antes de incorporar cada lote, compara los ID de movimiento y los campos de negocio con lo recibido. Separa las repeticiones idénticas de los conflictos de contenido. Para refrescar el informe, recupera por `id_funcion` las fechas que cambian. Conserva los controles por lote y por fecha de negocio. Demuestra qué ocurre cuando vuelves a leer el último archivo.

Si utilizas servicios en la nube, trabaja en un entorno autorizado de ensayo, revisa el costo, limita el acceso a las tablas necesarias y evita ejecuciones programadas innecesarias. Retira únicamente los recursos temporales creados para esta práctica.

## Referencias de Microsoft

[PBIDS y orígenes de datos](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-data-sources) · [Actualización incremental](https://learn.microsoft.com/en-us/power-bi/connect-data/incremental-refresh-configure) · [Azure SQL en Power Query](https://learn.microsoft.com/en-us/power-query/connectors/azure-sql-database) · [DirectQuery](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-directquery-about) · [Plegado de consultas](https://learn.microsoft.com/en-us/power-query/query-folding-basics) · [Analizador de rendimiento](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-performance-analyzer) · [Azure SQL en Data Factory](https://learn.microsoft.com/en-us/azure/data-factory/connector-azure-sql-database) · [ADLS Gen2 en Data Factory](https://learn.microsoft.com/en-us/azure/data-factory/connector-azure-data-lake-storage)

[Entrega 14](../../guia/ENTREGA_14.md) · [Ingeniería y arquitectura](../../guia/INGENIERIA_Y_ARQUITECTURA.md)
