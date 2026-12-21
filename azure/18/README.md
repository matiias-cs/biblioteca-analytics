# Ronda · Recupera un cierre semanal

El operador de Ronda recibe dos archivos. Cada traslado empieza en la fecha de despacho y puede tener varias recepciones. El director solo quiere ver semanas completas. Tu decisión consiste en aceptar un lote nuevo, ignorar una repetición o detener la publicación.

## Prueba sin contratar servicios

Con el ZIP extraído, abre una terminal en la carpeta que contiene `INICIO.html`. Necesitas Python 3.10 o posterior. No se conecta a Azure. El [simulador](simular.py) lee [viajes](../../datos/csv_18/viajes_ro.csv) y [recibos](../../datos/csv_18/recibos_ro.csv) y guarda el estado en una base SQLite temporal durante cada comando.

Antes de ejecutar, predice el último día que se debería mostrar al usuario en cada intento.

```bash
python azure/18/simular.py 7 14 21
python azure/18/simular.py 7 14 14 21
python azure/18/simular.py 7 21
python azure/18/simular.py 7 fallo14 14 21
python azure/18/simular.py 7 14 cambio14 21
```

Cada número es el último día de la semana. En `fallo14` se interrumpe la carga antes de la confirmación. En `cambio14` se cambia una cantidad del lote en memoria. La columna `dia` identifica lo que realmente ve el lector después del intento. `retenido` indica que el intento no se aplicó. El programa continúa para que observes si una repetición posterior recupera el estado.

| Intento | Predicción que debes anotar | Evidencia para revisar |
|---|---|---|
| Normal | Cuánto seguirá en camino | Enviadas menos entregadas |
| Repetido | Qué cambia al recibir el mismo archivo | Claves y acumulados |
| Semana omitida | Qué fecha mostrarías en el informe | Último cierre confirmado |
| Fallo | Qué filas sobreviven a la interrupción | Recuentos antes y después |
| Corrección | Qué hacer con una versión diferente | Registro de la versión original |

## Cómo probar el diseño con Azure

Puedes completar todo el laboratorio localmente. Si ya tienes un entorno de práctica autorizado, puedes aplicar este diseño. El uso de recursos en la nube puede generar cargos.

1. En Azure Data Lake Storage Gen2 separa las entradas por fuente y fecha de operación. Los días 22 a 24 quedan fuera del cierre. Conserva la copia de entrada y distingue las versiones de cada semana.
2. En Azure Data Factory define el cierre esperado, el identificador de intento y las rutas como parámetros. Copia los dos lotes a tablas de preparación independientes. Registra cuántas filas leyó cada paso.
3. En Azure SQL Database valida claves, cantidades y cobertura. En el mismo procedimiento transaccional actualiza los hechos y el registro de lote aprobado. Publica la vista de lectura únicamente tras la confirmación. Si cargas tablas por tu cuenta, evita volver a insertar el mismo contenido desde la carga completa.
4. En Power BI muestra el último día aprobado junto al saldo. Compara la secuencia de versiones con la bitácora local. Si hay una corrección autorizada, prepara y valida una versión nueva antes de reemplazar la visible.
5. No guardes credenciales en los archivos. Al terminar revisa el consumo y desactiva las programaciones que hayas creado para la práctica.

Para probar las consultas en una base vacía de práctica, elige [PostgreSQL](../../datos/carga_18_postgresql.sql) o [SQL Server y Azure SQL](../../datos/carga_18_sqlserver.sql). Las cargas crean tablas con el prefijo `lab_` y no intervienen en el simulador.

[Particiones](../../practicas/RT-406.md) · [Reintentos](../../practicas/RT-407.md) · [Miniproyecto](../../practicas/MP-077.md) · [Guardia del viernes](../../practicas/SE-028.md)

[Entrega 18](../../guia/ENTREGA_18.md) · [Índice](../../README.md)
