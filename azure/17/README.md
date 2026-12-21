# Ámbar · Del archivo al informe

¿Sigue siendo válido el tablero de ventas cuando falta el costo de los ingredientes? Intenta responder con los [activos](../../datos/csv_17/activos_am.csv) y [arcos](../../datos/csv_17/arcos_am.csv) antes de ejecutar nada. El día 2 sirve para probar tu respuesta.

## Ensayo local

Abre la terminal en la carpeta que contiene `INICIO.html`. El [simulador](simular.py) usa Python 3.10 o posterior y la biblioteca estándar. Trabaja en memoria y no modifica archivos. Toma los [controles](../../datos/csv_17/pruebas_am.csv) del día indicado.

```bash
python azure/17/simular.py --dia 2
python azure/17/simular.py --dia 14 --caso original
python azure/17/simular.py --dia 14 --caso costos
python azure/17/simular.py --dia 14 --caso incompleto
python azure/17/simular.py --dia 14 --caso recuperado
```

| Escenario | Qué cambia | Qué comprobar |
|---|---|---|
| original | Se conservan las pruebas de origen | Distingue fallo propio y dependencia afectada |
| costos | Se corrige únicamente el nodo 2 | Revisa qué informes siguen pendientes |
| incompleto | Se subsanan los fallos, falta la prueba de 12 | El comando debe detenerse con un código de error |
| recuperado | Se corrigen los fallos y están todas las pruebas | Comprueba la cobertura antes de publicar |
| duplicado | Se repite una prueba | El comando debe rechazar la entrada |
| ciclo | Se añade la dependencia de 12 a 1 | El comando debe detectar el ciclo |

Cada ejecución parte de los CSV originales. `fin_sano` indica la hora teórica de terminación en minutos sin incidentes. `trabajo` estima el esfuerzo de repetir los nodos afectados, en minutos de procesamiento sumados. Los informes son 9, 10, 11 y 12. Una fila con `afectado = 1` impide publicar ese nodo. El simulador no persiste estados. En el miniproyecto debes diseñar cómo conservarlos.

## Variante con Azure · Intermedio

El ensayo local sirve para resolver el bloque completo. Si ya cuentas con un entorno de prácticas autorizado, puedes contrastar allí tu diseño. El ejercicio no requiere que crees recursos. El uso de servicios puede generar cargos.

1. En Azure Data Lake Storage Gen2 prepara una carpeta exclusiva para el ejercicio. Guarda los cuatro CSV de Ámbar y conserva una copia de origen. Identifica cada intento mediante el día y la versión. No mezcles datos de otros negocios.
2. En una base de práctica vacía usa [la carga SQL](../../datos/carga_17_sqlserver.sql) si vas a empezar con las tablas precargadas. Para practicar la copia con Azure Data Factory crea tablas de entrada independientes y copia desde el lago a esas tablas. No vuelvas a insertar los mismos registros en las tablas precargadas. Comprueba 12 activos, 15 dependencias, 168 pruebas y 3 045 líneas de ventas.
3. Diseña una canalización parametrizada por día y versión. Valida claves y cobertura en tablas de entrada antes de ejecutar la propagación en Azure SQL Database. En una rama de error conserva el informe anterior y registra la causa. En la otra rama compara el manifiesto por informe y confirma su versión. Usa conexiones autorizadas con el mínimo de permisos y evita incluir datos de acceso en archivos.
4. Conecta Power BI a una vista que muestre la versión aprobada y el día de referencia de cada indicador. Prueba el día 14 con el control de Resumen ausente en una copia. Debe mantenerse visible la última versión aprobada y sus fechas.
5. Compara resultados con el ensayo local. Anota hora de inicio, duración, tamaños, errores y pasos repetidos. Al terminar, desactiva cualquier programación que hayas creado para la práctica y revisa el consumo.

## Puntos de partida

[Mapa de dependencias](../../practicas/RT-378.md) · [Orden de ejecución](../../practicas/RT-381.md) · [Control de publicación](../../practicas/MP-071.md) · [Simulación en tres rondas](../../practicas/SE-027.md)

[Entrega 17](../../guia/ENTREGA_17.md) · [Índice](../../README.md)
