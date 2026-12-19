# Entrega 10 · Un archivo nuevo y una cámara llena de flores

**50 actividades · 24 retos técnicos · 7 de razonamiento · 11 casos · 4 miniproyectos · 2 entrevistas · 2 simulaciones**

En **Pórtico** una reserva puede pasar de soles a céntimos de un archivo a otro. En **Brote** una flor puede agotarse el mismo día que otra acaba en la basura. En ambos negocios practicas cómo comprobar la cifra antes de decidir qué hacer con ella.

## Elige por dónde empezar

- **Si solo tienes 20 minutos**, resuelve [RA-062](../practicas/RA-062.md). Decide si pagarías una bonificación usando el saldo final de la tienda.
- **Si quieres subir de nivel en SQL**, compara dos maneras de contar reservas simultáneas en [RT-217](../practicas/RT-217.md). Usa la [guía de rendimiento](RENDIMIENTO.md) para medir el costo de cada consulta.
- **Si quieres probar un ejemplo interactivo**, abre RT-224 en INICIO.html. En «Revisa tu intento» elige cuántos ramos vender de cada lote y contrasta tu estimación al cierre del tercer día.
- **Si prefieres construir algo**, prueba [MP-036](../practicas/MP-036.md) para reconstruir un informe tras un fallo, [MP-037](../practicas/MP-037.md) para evaluar una cámara de conservación, [MP-038](../practicas/MP-038.md) para diseñar el tablero o [MP-039](../practicas/MP-039.md) para elegir una entrega urgente.
- **Si ya llevas varias entregas**, intenta [SE-018](../practicas/SE-018.md) o [SE-019](../practicas/SE-019.md) sin pistas. En el índice local las novedades se revelan por ronda.

## Cinco sesiones de una hora

| Área | Objetivo | Primer intento | Segunda parte |
|---|---|---|---|
| Ingeniería | Adapta el archivo y defiende la prueba de aceptación | [RT-208](../practicas/RT-208.md) · 40 min | [EN-019](../practicas/EN-019.md) · 20 min |
| Calidad | Decide cuándo publicar y a quién atender primero | [RT-213](../practicas/RT-213.md) · 40 min | [RA-065](../practicas/RA-065.md) · 20 min |
| Inventario | Calcula precios de equilibrio y revisa los cierres en cero | [RT-229](../practicas/RT-229.md) · 40 min | [RA-062](../practicas/RA-062.md) · 20 min |
| Finanzas | Busca los céntimos que faltan y compara las ausencias | [RT-219](../practicas/RT-219.md) · 40 min | [RA-063](../practicas/RA-063.md) · 20 min |
| Negocio | Elige una semana ganadora y defiende tu recomendación | [CN-092](../practicas/CN-092.md) · 40 min | [EN-020](../practicas/EN-020.md) · 20 min |

Estas sesiones combinan fichas existentes. Puedes saltar directamente a cualquier actividad.

## Preparación

Extrae el ZIP y abre [INICIO.html](../INICIO.html) en tu navegador. En **Prácticas** elige **Entrega 10** y una de las tres rutas. Si ya trabajaste en otra versión, exporta el progreso desde la anterior e impórtalo en la nueva. Hay 48 comprobaciones numéricas y 40 actividades con verificación de una tabla CSV en esta entrega. Evalúa aparte la calidad de tu explicación.

Los siete CSV nuevos suman 6 166 filas. Lee el [diccionario](../datos/README.md) o usa las reglas de tu ficha. En SQL, carga el grupo 10 una sola vez en una base de práctica con el archivo para [PostgreSQL](../datos/carga_10_postgresql.sql) o [SQL Server](../datos/carga_10_sqlserver.sql). Para ejecutar los ejemplos de Python deja [comun_10.py](../soluciones/codigo/comun_10.py) junto a los scripts. RT-213 admite simulación local y RT-215 y RT-228 incluyen alternativas SQL a PySpark.

## Ingeniería y arquitectura · 12

[Recorre los fundamentos](INGENIERIA_Y_ARQUITECTURA.md) a nivel básico e intermedio. Practica qué aceptar, qué conservar y qué publicar cuando el proveedor cambia el archivo.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-208 · El lunes cambió la unidad](../practicas/RT-208.md) | Python | Guiada | 40 min |
| [RT-209 · Una reserva, dos motivos de rechazo](../practicas/RT-209.md) | SQL Server o PostgreSQL | Semiguiada | 45 min |
| [RT-210 · Una carpeta, dos contratos](../practicas/RT-210.md) | Excel y Power Query | Semiguiada | 45 min |
| [RT-211 · El archivo perfecto al que le falta un día](../practicas/RT-211.md) | SQL Server o PostgreSQL | Independiente | 35 min |
| [RT-212 · ¿Quién necesita ver los importes?](../practicas/RT-212.md) | SQL y diseño de datos | Exploratoria | 30 min |
| [RT-213 · Una puerta para cada día](../practicas/RT-213.md) | Azure Data Factory o Python | Semiguiada | 40 min |
| [RT-214 · El proveedor promete compatibilidad](../practicas/RT-214.md) | Python | Independiente | 40 min |
| [RT-215 · Las dos columnas que no deben intercambiarse](../practicas/RT-215.md) | PySpark o SQL | Semiguiada | 55 min |
| [RT-216 · El archivo que pasó dos controles](../practicas/RT-216.md) | SQL Server o PostgreSQL | Independiente | 40 min |
| [MP-036 · De dos archivos a un informe que se pueda reconstruir](../practicas/MP-036.md) | Python y SQL | Semiguiada | 3–4 h |
| [EN-019 · ¿Aceptarías el archivo nuevo?](../practicas/EN-019.md) | Entrevista técnica | Independiente | 20 min |
| [SE-018 · Sesenta minutos antes de actualizar el informe](../practicas/SE-018.md) | SQL o Python | Independiente | 60 min |

## Práctica técnica · 18

SQL, Excel, Power BI, Python y una segunda práctica opcional de PySpark. Distingue las fichas con **Subir de nivel** de aquellas que introducen una **Habilidad nueva**.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-217 · ¿Cuántas personas caben a las doce?](../practicas/RT-217.md) | SQL Server o PostgreSQL | Independiente | 55 min |
| [RT-218 · Una ocupación con denominador propio](../practicas/RT-218.md) | Power BI | Semiguiada | 45 min |
| [RT-219 · Los céntimos que perdió la hoja](../practicas/RT-219.md) | Excel | Semiguiada | 40 min |
| [RT-220 · Una alerta que duró tres horas](../practicas/RT-220.md) | Python | Exploratoria | 50 min |
| [RT-221 · ¿Cuántas veces se agotó cada variedad?](../practicas/RT-221.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-222 · Una cifra mal escrita y dos alarmas](../practicas/RT-222.md) | Excel y Power Query | Guiada | 50 min |
| [RT-223 · El inventario que se multiplicaba los domingos](../practicas/RT-223.md) | Power BI | Semiguiada | 50 min |
| [RT-224 · El ramo recién llegado que debe salir primero](../practicas/RT-224.md) | Python | Exploratoria | 60 min |
| [RT-225 · Una sola imagen por sede](../practicas/RT-225.md) | SQL Server o PostgreSQL | Semiguiada | 45 min |
| [RT-226 · La factura del florista y el costo del mes](../practicas/RT-226.md) | Excel | Semiguiada | 45 min |
| [RT-227 · ¿Más reservas o más por reserva?](../practicas/RT-227.md) | Python | Independiente | 55 min |
| [RT-228 · ¿Son siete filas o siete días?](../practicas/RT-228.md) | PySpark o SQL | Semiguiada | 55 min |
| [RT-229 · Un céntimo separa ganar de perder](../practicas/RT-229.md) | Excel | Exploratoria | 40 min |
| [RT-230 · El canal que desapareció del denominador](../practicas/RT-230.md) | Power BI | Independiente | 55 min |
| [RT-231 · Dos escritorios, tres coincidencias](../practicas/RT-231.md) | SQL Server o PostgreSQL | Exploratoria | 60 min |
| [MP-037 · Una noche más en la cámara](../practicas/MP-037.md) | Python | Independiente | 2–3 h |
| [MP-038 · El tablero que abre la reunión de las ocho](../practicas/MP-038.md) | Power BI y SQL | Exploratoria | 3–4 h |
| [MP-039 · Un solo viaje de emergencia](../practicas/MP-039.md) | Python | Independiente | 2–3 h |

## Formación analítica · 20

Formula una pregunta, comprueba un supuesto y recomienda una acción. Los tres casos con datos públicos reutilizan los extractos históricos de Costco, Mercado Libre y Spotify con preguntas nuevas. Los escenarios comerciales son ficticios.

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RA-062 · La tienda cerró en cero. ¿Perdimos una venta?](../practicas/RA-062.md) | Razonamiento | Semiguiada | 20 min |
| [RA-063 · Dos verdades sobre las ausencias](../practicas/RA-063.md) | Razonamiento | Independiente | 20 min |
| [RA-064 · ¿Cuántos días de caja revisarías?](../practicas/RA-064.md) | Razonamiento | Exploratoria | 25 min |
| [RA-065 · El mismo error, dos prioridades](../practicas/RA-065.md) | Razonamiento | Semiguiada | 20 min |
| [RA-066 · ¿Qué representa un promedio de porcentajes?](../practicas/RA-066.md) | Razonamiento | Independiente | 20 min |
| [RA-067 · ¿Cuánto vale una hora vacía?](../practicas/RA-067.md) | Razonamiento | Exploratoria | 25 min |
| [RA-068 · Una merma con dos precios](../practicas/RA-068.md) | Razonamiento | Independiente | 15 min |
| [CN-087 · Las 36 semanas que nadie presentó](../practicas/CN-087.md) | Herramienta libre | Semiguiada | 35 min |
| [CN-088 · Si Brasil cediera terreno](../practicas/CN-088.md) | Herramienta libre | Independiente | 40 min |
| [CN-089 · La promoción tiene un piso](../practicas/CN-089.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-090 · Dos escritorios con ruedas](../practicas/CN-090.md) | Herramienta libre | Independiente | 50 min |
| [CN-091 · ¿Con quién se queda la última caja?](../practicas/CN-091.md) | Herramienta libre | Exploratoria | 40 min |
| [CN-092 · La semana del récord engañoso](../practicas/CN-092.md) | Herramienta libre | Semiguiada | 40 min |
| [CN-093 · Mediodía con una sola persona de apoyo](../practicas/CN-093.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-094 · Un ramo de Rosa no es uno de Iris](../practicas/CN-094.md) | Herramienta libre | Independiente | 35 min |
| [CN-095 · Una cortesía de media tarifa](../practicas/CN-095.md) | Herramienta libre | Semiguiada | 40 min |
| [CN-096 · El regalo más caro de la semana](../practicas/CN-096.md) | Herramienta libre | Exploratoria | 40 min |
| [CN-097 · El informe incompleto que parecía definitivo](../practicas/CN-097.md) | Herramienta libre | Independiente | 50 min |
| [EN-020 · Una mala semana con una buena cifra](../practicas/EN-020.md) | Entrevista de negocio | Exploratoria | 20 min |
| [SE-019 · La última ruta del repartidor](../practicas/SE-019.md) | Herramienta libre | Exploratoria | 60 min |

[97 casos de estudio](CASOS.md) · [Cómo practicar y evaluarte](EMPIEZA.md) · [Plan general](RUTA.md) · [Índice acumulativo](../README.md)
