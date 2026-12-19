# Entrega 07 · ¿Qué cambia cuando miras el detalle?

**50 prácticas nuevas** · 24 retos técnicos · 7 ejercicios de razonamiento · 11 casos de estudio · 4 miniproyectos · 2 entrevistas · 2 simulaciones

[Conservar mi progreso](EMPIEZA.md) · [Casos y rúbrica](CASOS.md) · [Medir rendimiento](RENDIMIENTO.md) · [Diccionario](../datos/README.md)

**Voltio** tiene un problema con las tarifas de recarga eléctrica. Un día, dos contratos y un solo comprobante. Reconstruye el precio, detecta el origen de las diferencias y defiende tu decisión ante Operaciones. Empieza con [RT-136](../practicas/RT-136.md).

**Lomo Azul** quiere vender dos libros juntos. Una pareja parece imbatible hasta que cambias el período o descuentas las devoluciones. Decide qué pondrías en el escaparate y cuánto pagarías por promocionarlo. Empieza con [RT-137](../practicas/RT-137.md).

## Si tienes una hora

Cada sesión combina dos actividades del banco. En `INICIO.html` abre **Sesiones de una hora** para ver tu avance. Para entrenar sin ayuda, activa **Sin pistas** antes de resolver.

| Área | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| SQL | Revisa una factura y defiende el historial | [RT-136](../practicas/RT-136.md) · 40 min | [EN-013](../practicas/EN-013.md) · 20 min |
| Excel | Cuenta libros y decide el mínimo de cestas | [RT-137](../practicas/RT-137.md) · 35 min | [RA-046](../practicas/RA-046.md) · 25 min |
| Power BI | Distingue personas, incidencias y sesgos | [RT-139](../practicas/RT-139.md) · 40 min | [RA-045](../practicas/RA-045.md) · 20 min |
| Python | Prueba los intervalos y explica el saldo | [RT-138](../practicas/RT-138.md) · 45 min | [RA-041](../practicas/RA-041.md) · 15 min |
| Criterio analítico | Interpreta la afinidad y elige el escaparate | [RA-042](../practicas/RA-042.md) · 20 min | [CN-060](../practicas/CN-060.md) · 40 min |

## Tres casos con informes de empresas

| Caso | Pregunta |
|---|---|
| [CN-054](../practicas/CN-054.md) · Costco | ¿Qué cambia si el trimestre dura una semana menos? |
| [CN-055](../practicas/CN-055.md) · Amazon | ¿Qué parte del resultado operativo y de su aumento corresponde a AWS? |
| [CN-056](../practicas/CN-056.md) · McDonald's | ¿Publicarías un cuadro con un millón de diferencia? |

Los encargos son ficticios. Cada ficha trae las cifras históricas, el enlace a la fuente y una respuesta orientativa. Antes de abrirla, escribe tu decisión, un argumento en contra y el dato que te haría cambiar de opinión.

## Elige tu ruta

| Quiero practicar | Orden sugerido |
|---|---|
| SQL y rendimiento | [RT-136](../practicas/RT-136.md) · [RT-140](../practicas/RT-140.md) · [RT-144](../practicas/RT-144.md) · [RT-148](../practicas/RT-148.md) · [RT-152](../practicas/RT-152.md) · [RT-156](../practicas/RT-156.md) |
| Excel y Power Query | [RT-137](../practicas/RT-137.md) · [RT-141](../practicas/RT-141.md) · [RT-145](../practicas/RT-145.md) · [RT-149](../practicas/RT-149.md) · [RT-153](../practicas/RT-153.md) · [MP-027](../practicas/MP-027.md) |
| Power BI y DAX | [RT-139](../practicas/RT-139.md) · [RT-143](../practicas/RT-143.md) · [RT-147](../practicas/RT-147.md) · [RT-151](../practicas/RT-151.md) · [RT-155](../practicas/RT-155.md) · [MP-024](../practicas/MP-024.md) |
| Python y pruebas | [RT-138](../practicas/RT-138.md) · [RT-142](../practicas/RT-142.md) · [RT-146](../practicas/RT-146.md) · [RT-150](../practicas/RT-150.md) · [RT-154](../practicas/RT-154.md) · [RT-157](../practicas/RT-157.md) · [MP-025](../practicas/MP-025.md) |
| Primeros pasos en PySpark y un cierre en Azure | [RT-158](../practicas/RT-158.md) · [RT-159](../practicas/RT-159.md) · [MP-026](../practicas/MP-026.md) |
| Casos con informes públicos | [CN-054](../practicas/CN-054.md) · [CN-055](../practicas/CN-055.md) · [CN-056](../practicas/CN-056.md) |
| Decisiones con límites de tiempo o presupuesto | [CN-057](../practicas/CN-057.md) · [CN-058](../practicas/CN-058.md) · [CN-059](../practicas/CN-059.md) · [CN-061](../practicas/CN-061.md) · [CN-062](../practicas/CN-062.md) |
| De la hipótesis a la presentación | [RA-043](../practicas/RA-043.md) · [RA-044](../practicas/RA-044.md) · [RA-047](../practicas/RA-047.md) · [CN-063](../practicas/CN-063.md) · [CN-064](../practicas/CN-064.md) · [EN-014](../practicas/EN-014.md) · [SE-012](../practicas/SE-012.md) · [SE-013](../practicas/SE-013.md) |

## Preparación

Los seis CSV de esta tanda contienen **12 757 filas** y están en `datos/csv_07`. Si ya tienes los seis grupos anteriores, añade solo el grupo 07 en tu motor. También puedes usarlo por separado.

- **Voltio** · [recargas.csv](../datos/csv_07/recargas.csv) · [vigencias.csv](../datos/csv_07/vigencias.csv) · [planes.csv](../datos/csv_07/planes.csv)
- **Lomo Azul** · [cestas.csv](../datos/csv_07/cestas.csv) · [detalle.csv](../datos/csv_07/detalle.csv) · [libros.csv](../datos/csv_07/libros.csv)
- **Grupo 07** · [PostgreSQL](../datos/carga_07_postgresql.sql) · [SQL Server](../datos/carga_07_sqlserver.sql)

Las fichas RT-158 y RT-159 introducen PySpark. Puedes reservarlas para después o resolver sus variantes en pandas y SQL. MP-026 incluye una alternativa en Python para practicar sin crear recursos de Azure. Consulta la [preparación](EMPIEZA.md) para ejecutar los ejemplos.

## Comprobaciones de tablas

Estas 27 prácticas permiten comprobar un CSV completo en `INICIO.html` sin abrir la solución. Para ver solo estas fichas, combina **Entrega 07** y **Comprobar CSV**.

[RT-136](../practicas/RT-136.md) · [RT-137](../practicas/RT-137.md) · [RT-138](../practicas/RT-138.md) · [RT-139](../practicas/RT-139.md) · [RT-140](../practicas/RT-140.md) · [CN-058](../practicas/CN-058.md) · [RT-141](../practicas/RT-141.md) · [RT-142](../practicas/RT-142.md) · [RT-143](../practicas/RT-143.md) · [RT-144](../practicas/RT-144.md) · [MP-024](../practicas/MP-024.md) · [RT-147](../practicas/RT-147.md) · [RT-148](../practicas/RT-148.md) · [RT-149](../practicas/RT-149.md) · [RT-150](../practicas/RT-150.md) · [CN-061](../practicas/CN-061.md) · [RT-151](../practicas/RT-151.md) · [MP-025](../practicas/MP-025.md) · [RT-152](../practicas/RT-152.md) · [RT-153](../practicas/RT-153.md) · [RT-154](../practicas/RT-154.md) · [MP-027](../practicas/MP-027.md) · [RT-156](../practicas/RT-156.md) · [RT-157](../practicas/RT-157.md) · [RT-158](../practicas/RT-158.md) · [RT-159](../practicas/RT-159.md) · [MP-026](../practicas/MP-026.md)

## Las 50 fichas en orden sugerido

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-136 · Dos tarifas en el mismo enchufe](../practicas/RT-136.md) | SQL Server o PostgreSQL | Guiada | 40 min |
| [RA-041 · El saldo que engaña](../practicas/RA-041.md) | Razonamiento | Guiada | 15 min |
| [CN-054 · La semana que faltaba](../practicas/CN-054.md) | Herramienta libre | Semiguiada | 35 min |
| [RT-137 · El libro que aparece dos veces](../practicas/RT-137.md) | Excel | Guiada | 35 min |
| [RT-138 · El día sin contrato](../practicas/RT-138.md) | Python | Semiguiada | 45 min |
| [CN-057 · Una sola corrección antes del viernes](../practicas/CN-057.md) | Herramienta libre | Independiente | 45 min |
| [RT-139 · Cuatro puntos y un solo socio](../practicas/RT-139.md) | Power BI | Semiguiada | 40 min |
| [RA-042 · El sentido de una flecha](../practicas/RA-042.md) | Razonamiento | Semiguiada | 20 min |
| [RT-140 · El estante de las parejas](../practicas/RT-140.md) | SQL Server o PostgreSQL | Semiguiada | 40 min |
| [CN-058 · ¿Quién paga el embalaje?](../practicas/CN-058.md) | Herramienta libre | Semiguiada | 45 min |
| [RT-141 · La combinación que ensanchó el archivo](../practicas/RT-141.md) | Excel | Guiada | 45 min |
| [CN-055 · Tres formas de entender el peso de AWS](../practicas/CN-055.md) | Herramienta libre | Independiente | 45 min |
| [RT-142 · La cesta de seis títulos](../practicas/RT-142.md) | Python | Independiente | 45 min |
| [RA-043 · Quedan tres minutos para la llamada](../practicas/RA-043.md) | Razonamiento | Exploratoria | 15 min |
| [RT-143 · La portada y las cestas vacías](../practicas/RT-143.md) | Power BI | Semiguiada | 40 min |
| [CN-059 · ¿Alcanza una sola llamada?](../practicas/CN-059.md) | Herramienta libre | Exploratoria | 35 min |
| [RT-144 · La sombra del plan anterior](../practicas/RT-144.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RA-044 · El cartel del 25×](../practicas/RA-044.md) | Razonamiento | Independiente | 20 min |
| [RT-145 · ¿Cuánto tiene que vender el cupón?](../practicas/RT-145.md) | Excel | Semiguiada | 40 min |
| [MP-024 · El tablero que permite reclamar un cargo](../practicas/MP-024.md) | SQL y Power BI | Independiente | 3–4 h |
| [RT-146 · Una búsqueda por fecha contra miles de cruces](../practicas/RT-146.md) | Python | Independiente | 55 min |
| [CN-056 · El millón que no cuadra](../practicas/CN-056.md) | Herramienta libre | Exploratoria | 40 min |
| [RT-147 · El promedio que cambia con el mapa](../practicas/RT-147.md) | Power BI | Independiente | 45 min |
| [RA-045 · Una muestra elegida por el propio error](../practicas/RA-045.md) | Razonamiento | Independiente | 20 min |
| [RT-148 · La migración que reescribió el pasado](../practicas/RT-148.md) | SQL Server o PostgreSQL | Exploratoria | 50 min |
| [CN-060 · La segunda pareja más frecuente](../practicas/CN-060.md) | Herramienta libre | Independiente | 40 min |
| [RT-149 · Dos formas de cerrar la semana](../practicas/RT-149.md) | Excel | Semiguiada | 45 min |
| [EN-013 · ¿Y si solo guardamos la última tarifa?](../practicas/EN-013.md) | Razonamiento | Independiente | 20 min |
| [RT-150 · La dupla que dejó de funcionar](../practicas/RT-150.md) | Python | Independiente | 55 min |
| [CN-061 · El límite de 80 comprobantes](../practicas/CN-061.md) | Herramienta libre | Independiente | 45 min |
| [RT-151 · Una compra, dos direcciones](../practicas/RT-151.md) | Power BI | Semiguiada | 45 min |
| [MP-025 · Club de lectura con una sola vitrina](../practicas/MP-025.md) | Python y Excel | Exploratoria | 3–4 h |
| [RT-152 · Una recomendación que llega tarde](../practicas/RT-152.md) | SQL Server o PostgreSQL | Semiguiada | 35 min |
| [RA-046 · ¿Quién decidió que cien era suficiente?](../practicas/RA-046.md) | Razonamiento | Exploratoria | 25 min |
| [RT-153 · Una bandeja para diez revisiones](../practicas/RT-153.md) | Excel | Independiente | 50 min |
| [CN-062 · La editorial que quiere cobrar por cada par](../practicas/CN-062.md) | Herramienta libre | Exploratoria | 40 min |
| [RT-154 · El correo que adelanta una tarifa](../practicas/RT-154.md) | Python | Semiguiada | 50 min |
| [MP-027 · El catálogo que financiará la próxima feria](../practicas/MP-027.md) | Excel | Independiente | 2–3 h |
| [RA-047 · El cambio que nadie vio](../practicas/RA-047.md) | Razonamiento | Exploratoria | 20 min |
| [CN-063 · El informe de una sola cuenta](../practicas/CN-063.md) | Herramienta libre | Semiguiada | 30 min |
| [RT-155 · Una pareja a elección del lector](../practicas/RT-155.md) | Power BI | Exploratoria | 60 min |
| [RT-156 · Un ejemplo por estación para la reunión](../practicas/RT-156.md) | SQL Server o PostgreSQL | Independiente | 50 min |
| [EN-014 · Convénceme de quitar ese gráfico](../practicas/EN-014.md) | Razonamiento | Exploratoria | 20 min |
| [CN-064 · El pedido de reposición de Mareas](../practicas/CN-064.md) | Herramienta libre | Independiente | 40 min |
| [RT-157 · El paquete devuelto a medias](../practicas/RT-157.md) | Python | Independiente | 35 min |
| [SE-012 · El cierre de las seis y el falso cero](../practicas/SE-012.md) | Herramienta libre | Independiente | 60 min |
| [RT-158 · Tu primer cierre en PySpark](../practicas/RT-158.md) | PySpark | Guiada | 50 min |
| [RT-159 · ¿Dónde quedó el filtro?](../practicas/RT-159.md) | PySpark | Semiguiada | 55 min |
| [MP-026 · Seis archivos para el cierre de la red](../practicas/MP-026.md) | Azure SQL Database o Python | Semiguiada | 2–3 h |
| [SE-013 · El escaparate cambia de canal](../practicas/SE-013.md) | Herramienta libre | Independiente | 60 min |


[Entrega 06](ENTREGA_06.md) · [Índice general](../README.md)
