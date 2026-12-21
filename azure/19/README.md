# Laboratorio 19 · Un cierre que resiste las interrupciones

El banco envía un archivo de cobros en cinco partes. En la tercera se corta la conexión. Si el proceso vuelve al principio, Finanzas podría contar un pago dos veces. Si salta una parte, faltará dinero. **¿Qué debe quedar confirmado antes de avanzar?**

Empieza con [RT-437](../../practicas/RT-437.md), implementa la lectura en [RT-440](../../practicas/RT-440.md) y reúne las pruebas en [MP-084](../../practicas/MP-084.md). Usa Python 3.10 o posterior desde la carpeta donde está `INICIO.html`. Puedes hacer todo el laboratorio en tu equipo.

## Reproduce una interrupción

Antes de ejecutar [simular.py](simular.py), dibuja tres columnas con el intento, el último lote confirmado y las filas que deben quedar. Predice qué ocurrirá con la segunda recepción del lote 3.

```bash
python azure/19/simular.py 1 2 fallo3 3 3 4 5
python azure/19/simular.py 1 3 2 cambio2
```

Cada ejecución empieza con una base SQLite en memoria vacía. `fallo3` interrumpe la transacción después de insertar el detalle. `cambio2` reenvía el lote 2 con un importe modificado. Distingue una repetición idéntica de un cambio que merece revisión. Un lote que queda en espera necesita un nuevo intento explícito.

<details>
<summary>Compara tu predicción</summary>

En el primer ensayo quedan 300 filas tras el fallo. El lote 3 confirmado eleva la cuenta a 450 y repetirlo la mantiene en 450. El total final es 729. En el segundo, el lote 3 espera y la copia alterada del 2 se aparta para revisar. El último lote confirmado es el 2 y quedan 300 filas. Todavía son registros de recepción, incluidas las revisiones.

</details>

## Lee la API local

En una terminal ejecuta `python azure/19/api.py`. Abre `http://127.0.0.1:8819/remesas?cursor=0` en el navegador. Busca `filas` y `siguiente`. Solicita el cursor devuelto hasta que recibas `null`. Guarda la identidad física de cada fila antes de depurar los abonos. El [servidor de práctica](api.py) lee los CSV locales.

Prueba tu cliente y luego ejecuta `python soluciones/codigo/RT-440.py` en otra terminal con pandas instalado. El cliente de referencia repite la segunda página y contrasta los resultados con una lectura sin repeticiones. Detén el servidor con Ctrl+C. Ejecuta `python soluciones/codigo/MP-084.py` para contrastar el cierre por lotes.

## Lleva el diseño a Azure

| Componente | Qué diseñar | Prueba que debe pasar |
|---|---|---|
| Azure Data Lake Storage | Copia original por extracción y lote, con identidad y recuento | Una repetición no reemplaza la evidencia original. |
| Azure Data Factory | Lectura del cursor, copia a una zona temporal y validación antes de avanzar | Al reintentar la tercera página se conservan las dos confirmadas. |
| Azure SQL Database | Clave única por extracción y lote, transacción para detalle y registro de confirmación | Dos procesos simultáneos solo confirman una vez. Prueba [RT-441](../../practicas/RT-441.md). |
| Power BI | Lectura del último corte que superó todos los controles | El tablero conserva el corte anterior si falta una página. |

Un archivo copiado y una transacción SQL pertenecen a sistemas distintos. Registra la ruta de origen y el estado de publicación para poder reconciliarlos tras un fallo. El simulador local permite ensayar la lógica. Deja anotado qué faltaría probar con los servicios reales.

[Entrega 19](../../guia/ENTREGA_19.md) · [Índice](../../README.md)
