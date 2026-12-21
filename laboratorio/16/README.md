# Repara · De la API al informe semanal

> **Habilidades nuevas · API REST, SQLite y VBA · Básico a intermedio**

Durante cuatro semanas una cadena de talleres recibe órdenes y correcciones. Antes de publicar el reporte hay que saber qué versión cuenta, qué se excluye y qué ocurre si una carga se corta a la mitad. Los datos son simulados. Para la API y el script de cierre usa Python 3.11 o posterior. Ambos funcionan en local con la biblioteca estándar. Para los cuadernos usa también pandas y Jupyter.

## Elige dónde entrar

| Objetivo | Abre primero | Evidencia que te llevarás |
|---|---|---|
| Hacer una petición HTTP | [RT-353](../../practicas/RT-353.md) | Dos páginas leídas desde una API real de práctica |
| Limpiar datos con pandas | [RT-361](../../practicas/RT-361.md) | Perfil de textos, fechas y códigos sin correspondencia |
| Integrar un cierre | [MP-065](../../practicas/MP-065.md) | Base SQLite, dos salidas de control y reporte semanal |
| Diseñar el modelo | [MP-066](../../practicas/MP-066.md) | Modelo con órdenes, pagos, repuestos y metas |
| Escribir macros | [RT-371](../../practicas/RT-371.md) | Libro propio con parámetros, botones y registro |
| Ensayar una incidencia | [SE-026](../../practicas/SE-026.md) | Decisión de publicación y recuperación de un corte |

Trabaja sobre una copia extraída del ZIP. Los comandos parten de la carpeta donde está INICIO.html. Las rutas del código se resuelven desde los scripts. Si Windows reconoce `py` en lugar de `python`, puedes usarlo en los ejemplos.

## 1. La API en tu computadora

Prueba [primer_get.py](primer_get.py). El programa levanta un servicio temporal en el equipo, hace un GET y lo cierra. Los cuadernos que usan esta API incluyen el mismo mecanismo. No necesitas credenciales ni internet.

```bash
python laboratorio/16/primer_get.py
```

Si quieres construir un cliente propio en otra ventana, usa el [servidor local](api_local.py). Déjalo funcionando en una terminal y escribe `http://127.0.0.1:8765/v1/ordenes` en el navegador o en tu programa. Ctrl+C lo cierra. Puedes indicar otro puerto libre con `--puerto 8766`. Reinicia al cambiar de escenario. El servidor solo escucha en el equipo local.

```bash
python laboratorio/16/api_local.py --escenario normal
```

**Contrato del GET.** Cada respuesta satisfactoria incluye `pagina`, `total`, `items` y `siguiente`. Las páginas normales contienen 30 registros. El manifiesto de este corte anuncia 600 eventos consecutivos del 1 al 600. Envía el cursor devuelto como parámetro `cursor` sin interpretarlo. Termina cuando `siguiente` sea null. Cada evento incluye cuatro enteros (`evento`, `lote`, `orden`, `rev`) y cinco textos (`sede_txt`, `tipo_txt`, `dia_txt`, `min_txt`, `estado_rp`). Los textos vacíos son posibles. Un cursor inválido devuelve 400.

| Escenario | Qué debes poner a prueba |
|---|---|
| `normal` | Continuidad, claves, contrato y total final |
| `pausa` | El primer intento de la página 3 devuelve 429 con Retry-After en segundos |
| `ocupado` | La página 3 devuelve 503 de forma persistente |
| `ciclo` | Un cursor ya visitado vuelve a aparecer |
| `esquema` | Un registro trae una clave inesperada |
| `hueco` | La fecha de cierre parece correcta pero falta un evento |

Usa un tiempo de espera de cuatro segundos por solicitud y un tope de 25 páginas para este ejercicio. En 429 respeta la espera indicada. En 503 espera uno y luego dos segundos. Permite como máximo tres intentos por página. Las respuestas 400 y las incompatibilidades del contrato requieren revisar la petición o los datos. Distingue una repetición de un evento técnico de dos llegadas válidas con la misma revisión comercial.

## 2. Del historial al modelo

El [historial](../../datos/csv_16/capturas_rp.csv) está desordenado a propósito. En pandas usa `keep_default_na=False` al cargar el CSV si necesitas distinguir el literal NA del texto vacío. En SQL los vacíos de fecha y duración se cargan como NULL. La tabla de alias vincula abreviaturas con los servicios 1 diagnóstico, 2 pantalla, 3 batería y 4 conector.

| Fuente | Una fila representa | Clave y control |
|---|---|---|
| capturas_rp | Un mensaje recibido | evento único, mayor revisión por orden |
| sedes_rp | Una sucursal | id_sucursal y código local_rp únicos |
| alias_rp | Una forma reconocida de nombrar el servicio | clave_rp única, varios alias por servicio |
| precios_rp | Una versión de la tarifa | id_tarifa, un intervalo vigente por servicio y día |
| piezas_rp | Una pieza utilizada | id_pieza, varias por orden |
| depositos_rp | Un abono o una reversión | id_abono, importe firmado |
| metas_rp | Un objetivo semanal | id_sucursal y semana |
| partes_rp | Una reparación válida | orden única, bruto y coste en céntimos |

Para practicar ETL reserva [partes_rp.csv](../../datos/csv_16/partes_rp.csv) hasta la comparación final. Si empiezas por VBA, modelado o reportes, úsalo directamente. Las consultas SQL emplean el prefijo `lab_`. Escoge [PostgreSQL](../../datos/carga_16_postgresql.sql) o [SQL Server y Azure SQL](../../datos/carga_16_sqlserver.sql) en una base de práctica. El archivo SQLite del cierre es una salida independiente con tres tablas.

**Prueba de arquitectura.** Dibuja el grano de cada tabla antes de crear relaciones. Mantén la recepción por evento, la versión comercial por orden y revisión, y la salida válida por orden. Un informe de almacén puede incluir consumos sin parte válido. Acuerda cómo mostrarlos antes de usar la rentabilidad del taller.

### Comprueba tu propio ETL sin abrir la solución

Guarda tus resultados en una carpeta nueva. Usa CSV UTF-8 con coma, una fila de encabezados, números enteros sin separador de miles y sin índices de pandas. El [verificador](verificar_entrega.py) usa el [control de exclusiones](control_excluidas.txt) incluido en el ZIP. Acepta filas y columnas en otro orden, exige las claves correctas y señala campos distintos sin imprimir los importes de la solución.

| Archivo | Columnas |
|---|---|
| `partes_rp.csv` | orden, dia_serv, semana, id_sucursal, id_servicio, id_tarifa, minutos, bruto_cent, coste_cent, en_plazo |
| `excluidas.csv` | orden, evento, motivo, fallos |
| `semanal.csv` | semana, filas, bruto_cent, coste_cent, margen, en_plazo |

En excluidas, `evento` es el evento vigente, `motivo` es la primera causa en minúsculas y `fallos` cuenta todas las reglas incumplidas. La tabla semanal contiene solo órdenes válidas. Para revisar solo el detalle, y luego los tres archivos, sustituye `mi_entrega` por tu carpeta.

```bash
python laboratorio/16/verificar_entrega.py mi_entrega --solo partes
python laboratorio/16/verificar_entrega.py mi_entrega
```

Si una clave se repite o falta una columna, corrige primero la estructura. La coincidencia de los resultados no comprueba por sí sola que los reintentos y el manejo de errores estén bien diseñados.

## 3. Excel de escritorio y VBA

Para practicar desde cero crea un libro vacío y guárdalo en una carpeta local como `Repara.xlsm`. Los módulos se entregan por separado y se pueden revisar como texto. No tienes que modificar la configuración global de seguridad de Excel. Si tu entorno de trabajo restringe macros, practica en un entorno permitido.

1. Revisa [InicioRepara.bas](InicioRepara.bas). En el editor de Visual Basic de Excel de escritorio selecciona el proyecto de tu libro, usa Archivo e Importar archivo y elige ese módulo. En Windows puedes abrir el editor con Alt+F11.
2. Vuelve a Excel, abre la lista de macros con Alt+F8 y ejecuta `PrepararPractica`. Selecciona el archivo `datos/csv_16/partes_rp.csv` original. Este lector está diseñado para sus diez campos numéricos, separados por comas y sin comillas. No es un lector de CSV genérico.
3. Comprueba que aparezcan Datos, Informe y Registro. Datos contiene la tabla `PartesRP`. Informe tiene el parámetro de semana en C5 y la zona de salida B8:G15. Registro guarda intentos. El módulo evita reemplazar esas tres hojas. Guarda una copia limpia antes de las pruebas con errores.
4. Inserta tu propio módulo, escribe `Option Explicit` y resuelve [RT-371](../../practicas/RT-371.md) a [RT-377](../../practicas/RT-377.md). Puedes asignar una rutina pública sin parámetros a un botón de formulario. Para depurar, usa F8 y observa las variables en la ventana Locales. No hace falta importar las soluciones para empezar.

**Si es tu primera macro**, escribe esta prueba en un módulo estándar. Abre la ventana Inmediato con Ctrl+G en Windows, coloca el cursor dentro del procedimiento y usa F8. Modifica la semana en C5, vuelve a ejecutar y explica por qué no depende de la hoja activa.

```vb
Option Explicit

Public Sub InspeccionarLibro()
    Dim tabla As ListObject
    Set tabla = ThisWorkbook.Worksheets("Datos").ListObjects("PartesRP")
    Debug.Print "Filas", tabla.ListRows.Count
    Debug.Print "Semana", ThisWorkbook.Worksheets("Informe").Range("C5").Value2
End Sub
```

Si el editor no reconoce los saltos de línea al importar un módulo, abre el archivo como texto y pega el contenido desde `Option Explicit` en un módulo estándar vacío. No pegues la línea `Attribute VB_Name` en la ventana de código. Compila el proyecto desde el menú Depuración antes de ensayar.

**Prueba final.** Selecciona semana 1, luego 4 y luego 1. La salida de ambas semanas 1 debe coincidir. El registro debe conservar los tres intentos. Prueba una semana inválida y comprueba que se vea el periodo del último informe válido. Para el verificador numérico usa céntimos enteros, sin símbolo de moneda ni separadores de miles.

## 4. Una ruta opcional en Azure

Para [RT-359](../../practicas/RT-359.md) extrae los lotes en local y carga únicamente esos CSV simulados a una carpeta de práctica en ADLS Gen2. En Data Factory usa una lista de archivos esperados, una actividad ForEach y una copia con nombre parametrizado a una zona de preparación. Compara filas recibidas y claves distintas antes de habilitar la publicación en Azure SQL. Ensaya la ausencia de un lote y conserva el último corte válido. Revisa costes y detén los recursos de laboratorio al terminar.

La dirección 127.0.0.1 pertenece al equipo que realiza la llamada. El flujo de archivos funciona sin exponer tu API local. Para diseñar la variante con un servicio REST accesible por el entorno de integración, prueba la regla de paginación `QueryParameters.cursor` con `$.siguiente` y la colección `$.items`. Valida paginación, claves y reintentos en el origen específico.

## 5. Después de tu intento

Las referencias están separadas del material de inicio. La primera orden genera una carpeta de cierre nueva. La segunda provoca un fallo intencional y debe terminar con error sin crear otro cierre. La tercera genera un reporte de prueba directamente desde el parte de control. La última prepara los lotes para la variante en Azure.

```bash
python soluciones/codigo/cierre16.py --salida mis_cierres
python soluciones/codigo/cierre16.py --salida mis_cierres --escenario hueco
python soluciones/codigo/RT-370.py --semana 3 --salida mis_reportes
python soluciones/codigo/RT-359.py --salida mis_lotes
```

Cada cierre exitoso contiene `control.json`, `repara.sqlite`, `partes_rp.csv`, `excluidas.csv` y `semanal.csv`. Para llevar los datos de tu ETL a Excel, crea un libro de práctica nuevo y elige el parte de ese cierre en el selector. Prueba la misma colección de claves contra el archivo original. El orden físico puede cambiar.

Para practicar automatización desatendida, configura en el Programador de tareas de Windows una tarea de prueba con la ruta absoluta de tu intérprete, el script como primer argumento, una carpeta de salida de práctica y el directorio de inicio de la biblioteca. Ejecútala a demanda, registra el código de salida y revisa el resultado antes de probar una recurrencia. El script de cierre genera una versión por ejecución. El reporte semanal rechaza un destino existente. Ninguno envía correos ni publica en internet.

**Soluciones de VBA.** En otra copia del libro preparado importa [InformeRepara.bas](../../soluciones/codigo/InformeRepara.bas). Prueba `PerfilarParte`, `ValidarParte`, `ActualizarInforme`, `CompararLecturas` y `GenerarPDF`. La comparación de tiempos imprime los resultados en la ventana Inmediato. Para [MP-069](../../practicas/MP-069.md) importa además [AuditarRepara.bas](../../soluciones/codigo/AuditarRepara.bas) y ejecuta `CompararYExportar`. Selecciona la referencia original. El PDF se guarda en la carpeta local del libro si el nombre está libre. Los controles fijos de las macros corresponden a este corte simulado.

## Documentación opcional

[Conector REST de Data Factory](https://learn.microsoft.com/en-us/azure/data-factory/connector-rest) · [Exportar un rango a PDF](https://learn.microsoft.com/en-us/office/vba/api/excel.range.exportasfixedformat) · [Value2](https://learn.microsoft.com/en-us/office/vba/api/excel.range.value2) · [ScreenUpdating](https://learn.microsoft.com/en-us/office/vba/api/excel.application.screenupdating) · [Modelo en estrella](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)

[Entrega 16](../../guia/ENTREGA_16.md) · [Índice general](../../README.md)
