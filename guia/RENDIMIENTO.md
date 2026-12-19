# ¿De verdad mejoró mi solución?

Usa el comparador de `INICIO.html` en los retos técnicos y miniproyectos. Tú ejecutas las pruebas en tu herramienta y el comparador trabaja con los tiempos que escribes. Está disponible también para los ejercicios anteriores.

## Antes del cronómetro

1. Fija el mismo corte, filtros, volumen y resultado esperado para A y B. Guarda los datos de prueba o la semilla usada.
2. Compara las claves en ambos sentidos, el número de copias y los valores por clave. Comprueba vacíos y ceros. Si el orden es parte del encargo, contrástalo también. Un total coincidente puede ocultar dos errores.
3. Separa lo que quieras medir. Para investigar una operación concreta puedes preparar los datos antes. Si la pregunta es cuánto espera el usuario, incluye lectura, cálculo y entrega en las dos versiones.
4. Realiza un calentamiento por versión. Alterna A y B con tres o más repeticiones por versión y documenta motor, tamaño, caché y procesos que puedan interferir. No vacíes la caché de un servicio compartido para hacer estas prácticas.

## Al comparar

En **Comparar tiempos de dos soluciones** escribe milisegundos separados por espacios. Admite decimales con punto o coma. Marca la casilla solo si ya verificaste los resultados. Usa **Añadir medición a mis notas** antes de salir. Exporta el JSON desde **Mi progreso** para conservarlas.

Ejemplo ficticio con resultados idénticos. A tarda 120, 110 y 131 ms. B tarda 85, 90 y 92 ms. Las medianas son 120 y 90 ms. La reducción del tiempo mediano es (120 − 90) / 120 = 25 %. Un rango solapado es una señal para repetir las pruebas. Esta comparación descriptiva no demuestra significación estadística.

| Herramienta | Qué medir además del tiempo | Práctica |
|---|---|---|
| SQL Server y PostgreSQL | Filas por etapa, lecturas, ordenamientos y cambio de plan con filtros distintos | [RT-124](../practicas/RT-124.md) · [RT-131](../practicas/RT-131.md) |
| Azure SQL Database o SQL Server | Costo de escritura y espacio del índice | [RT-133](../practicas/RT-133.md) |
| Python | Memoria, preparación y costo de ordenar. Hay una prueba de 72 060 filas en la referencia | [RT-122](../practicas/RT-122.md) |
| Power BI | Tiempo de consulta DAX, dibujo y actualización, medidos por separado | [RT-127](../practicas/RT-127.md) · [MP-020](../practicas/MP-020.md) |
| Excel | Tiempo hasta ver el resultado actualizado, tamaño del libro y mantenimiento de las fórmulas | [RT-130](../practicas/RT-130.md) |

## Cómo defender tu resultado

Escribe una frase que incluya el volumen probado, el resultado que preservaste y las dos medianas. Añade el costo de la alternativa y una condición bajo la que repetirías el ensayo. Si la diferencia desaparece al repetirlo, indica que los tiempos observados son similares y explica qué criterio usarías para escoger.

[Entrega 06](ENTREGA_06.md) · [Índice general](../README.md)
