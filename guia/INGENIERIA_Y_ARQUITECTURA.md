# Fundamentos de ingeniería y arquitectura de datos

**Ruta para analistas · 14 actividades · Nivel básico a intermedio en arquitectura**

El objetivo es que puedas seguir una cifra desde el origen hasta un informe, encontrar dónde se alteró y corregirla sin perder el historial. Algunas tareas usan SQL, Python, Power BI o Excel a nivel avanzado. Puedes practicar el diseño en local sin contratar servicios.

La **ingeniería de datos** se ocupa aquí de recibir, validar, transformar y actualizar datos. La **arquitectura de datos** define dónde se guardan, cómo se relacionan y qué versión consulta cada usuario. La [formación analítica](CASOS.md) tiene su propio espacio para formular preguntas, contrastar explicaciones y recomendar decisiones.

## Una primera hora en el festival

[RT-185 · 40 min](../practicas/RT-185.md) compara el mismo resumen con ETL y ELT. [RT-187 · 20 min](../practicas/RT-187.md) propone rastrear los ocho soles de una compra hasta una celda. Usa el grupo 06. Las dos fichas pueden resolverse por separado.

## Del origen al informe

| Pregunta práctica | Qué aprenderás | Fichas |
|---|---|---|
| ¿Llegó lo que esperaba? | Un contrato de datos fija campos, tipos y controles de aceptación. Compruébalo con un duplicado que conserva el conteo. | [RT-184](../practicas/RT-184.md) |
| ¿Dónde transformo? | En ETL transformas antes de cargar al destino de consumo. En ELT cargas primero y transformas dentro del destino. | [RT-185](../practicas/RT-185.md) |
| ¿Qué conservo y qué publico? | Distingue archivos de origen en un Data Lake, datos integrados en un Data Warehouse y una vista de área en un Data Mart. Valora cuándo basta una solución más pequeña. | [RT-186](../practicas/RT-186.md) · [EN-017](../practicas/EN-017.md) |
| ¿Qué indicador se verá afectado? | El linaje enlaza campos originales, reglas y métricas. Úsalo para limitar el recálculo de datos tardíos. | [RT-187](../practicas/RT-187.md) · [MP-032](../practicas/MP-032.md) |
| ¿Qué cambió desde el cierre? | Un registro de captura de cambios (CDC) identifica operaciones. Una carga idempotente deja el mismo resultado al repetirla. | [RT-188](../practicas/RT-188.md) · [RT-189](../practicas/RT-189.md) |
| ¿Qué zona correspondía ese día? | El historial SCD tipo 2 guarda una fila por versión. La clave de versión conecta el hecho con la dimensión correcta. | [RT-190](../practicas/RT-190.md) · [RT-191](../practicas/RT-191.md) · [RT-192](../practicas/RT-192.md) |
| ¿Qué parte reutilizo mañana? | Practica las capas bronce, plata y oro y construye un almacén local con un resumen reproducible. | [RT-193](../practicas/RT-193.md) · [MP-033](../practicas/MP-033.md) |
| ¿Qué pasa si falla el lote? | Decide qué versión se puede mostrar, cómo gestionar un conflicto y cuándo confirmar el nuevo corte. | [SE-016](../practicas/SE-016.md) |

## Cuándo pasar al siguiente tema

Elige una cifra y explica qué representa una fila en cada etapa. Introduce un error en una copia. Muestra el control que lo detecta y repite la carga corregida. Si puedes defender por qué mantendrías la versión anterior o publicarías la nueva, ya tienes una evidencia útil para tu trabajo como analista.

Puedes guardar esta evidencia en las notas de la ficha. Usa **Guardar para repasar** cuando el resultado coincida y todavía te cueste explicar por qué.

**Alcance de las simulaciones.** El registro de cambios viene preparado. No se activa CDC en un servidor. Las carpetas locales representan funciones de almacenamiento. El ejercicio de medallón usa Spark local o SQL y el almacén de referencia se crea en una base temporal. Desplegar y administrar infraestructura no es necesario para esta ruta.

[Entrega 09](ENTREGA_09.md) · [Plan general](RUTA.md) · [Índice](../README.md)
