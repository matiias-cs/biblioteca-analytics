# Entrega 12 · Una liquidación corregida y dos colas de atención

**50 actividades · 24 retos técnicos · 7 de razonamiento · 11 casos de estudio · 4 miniproyectos · 3 entrevistas · 1 simulación**

En **Solana**, una lectura antigua puede corregirse después de emitir el informe. Debes decidir qué pago mostrar mientras el último archivo sigue en revisión. En **EcoVoz**, el porcentaje global de puntualidad ha mejorado. Averigua si quienes pedían ayuda recibieron un servicio mejor.

## Empieza según lo que quieras practicar

- **Azure** · [RT-256](../practicas/RT-256.md) te permite empezar con la conexión y el contexto de la base. Para probar marcas de agua usa [RT-258 en Jupyter](../cuadernos/RT-258.ipynb). El [laboratorio de Solana](../azure/12/README.md) incluye una alternativa local y otra con Azure SQL Database, Data Factory y Data Lake Storage Gen2.
- **Excel y Power BI** · [RT-266](../practicas/RT-266.md) separa kWh y céntimos. [RT-268](../practicas/RT-268.md) te pide comprobar los filtros del informe. Para practicar un escenario de atención, prueba [RT-276](../practicas/RT-276.md).
- **Python y PySpark** · [RT-269](../cuadernos/RT-269.ipynb) contrasta dos planes con Spark y [RT-279](../cuadernos/RT-279.ipynb) investiga los máximos de cola sin crear una fila por minuto.
- **Criterio de negocio** · [CN-113](../practicas/CN-113.md) plantea el pago de un bono. [EN-024](../practicas/EN-024.md) te invita a defender tu lectura de los datos en 90 segundos. En el índice local puedes abrir un ejemplo interactivo con cifras distintas en la zona de revisión de estas dos actividades.
- **Integración** · Termina con el [cierre recuperable de Solana](../practicas/MP-044.md) o la [sala de control de EcoVoz](../practicas/MP-047.md). Son proyectos de práctica y mantienen sus propios criterios de evaluación.

## Preparación

Extrae el ZIP completo. Abre `INICIO.html` en tu navegador, importa una copia de tu avance y elige la entrega 12. Si vienes de la edición anterior, conserva tus cuadernos resueltos por separado. Los nueve cuadernos nuevos están en el [catálogo](../cuadernos/README.md). Hay 48 preguntas de comprobación numérica y 44 verificadores de tablas nuevos.

Dispones de 12 724 filas en siete archivos con [diccionario de datos](../datos/README.md). Los archivos del lago son particiones del registro consolidado, por lo que solo se cuenta una vez cada evento. Para SQL basta con la carga del grupo 12 en una base de práctica. Elige [PostgreSQL](../datos/carga_12_postgresql.sql) o [SQL Server y Azure SQL Database](../datos/carga_12_sqlserver.sql).

## Cinco sesiones de una hora

| Tema | Objetivo | Primera parte | Segunda parte |
|---|---|---|---|
| Azure SQL | Distingue conexión, identidad y acceso | [RT-256](../practicas/RT-256.md) · 40 min | [EN-023](../practicas/EN-023.md) · 20 min |
| Calidad | Busca una sustitución que el total no delata | [RT-260](../practicas/RT-260.md) · 40 min | [RA-078](../practicas/RA-078.md) · 20 min |
| Excel | Separa energía registrada y remunerada | [RT-266](../practicas/RT-266.md) · 40 min | [RA-076](../practicas/RA-076.md) · 20 min |
| SQL | Reconstruye una tasa con ventana completa | [RT-270](../practicas/RT-270.md) · 40 min | [RA-079](../practicas/RA-079.md) · 20 min |
| Comunicación | Decide sobre el bono y defiende el titular | [CN-113](../practicas/CN-113.md) · 40 min | [EN-024](../practicas/EN-024.md) · 20 min |

## Ingeniería y arquitectura · 12 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-256 · Entré al servidor, ¿en qué base estoy?](../practicas/RT-256.md) | Azure SQL Database | Guiada | 40 min |
| [RT-257 · La carpeta que contiene días antiguos](../practicas/RT-257.md) | Azure Data Lake Storage Gen2 | Semiguiada | 35 min |
| [RT-258 · El reloj que dejó cuatro lecturas fuera](../practicas/RT-258.md) | Azure Data Factory y Python | Semiguiada | 50 min |
| [RT-259 · La anulación que reaparece en el informe](../practicas/RT-259.md) | Azure SQL Database o PostgreSQL | Independiente | 50 min |
| [RT-260 · Mismo total, archivo equivocado](../practicas/RT-260.md) | Azure Data Factory y Python | Independiente | 40 min |
| [RT-261 · El martes se reabre el mes cerrado](../practicas/RT-261.md) | Azure SQL Database y Power BI | Independiente | 55 min |
| [RT-262 · El lector que también ve el detalle](../practicas/RT-262.md) | Azure SQL Database y Azure Data Lake Storage Gen2 | Semiguiada | 45 min |
| [RT-263 · ¿Guardamos cinco copias completas?](../practicas/RT-263.md) | Azure Data Lake Storage Gen2 y Excel | Exploratoria | 45 min |
| [RT-264 · La tarjeta que suma todos los cierres](../practicas/RT-264.md) | Power BI y Azure SQL Database | Independiente | 50 min |
| [MP-044 · Del lago a una liquidación que se pueda repetir](../practicas/MP-044.md) | Azure Data Lake Storage Gen2, Data Factory y Azure SQL Database | Semiguiada | 3–4 h |
| [EN-023 · La conexión funciona en mi editor](../practicas/EN-023.md) | Azure SQL Database y Data Factory | Independiente | 20 min |
| [SE-022 · El cierre interrumpido a las seis](../practicas/SE-022.md) | Azure Data Factory y Azure SQL Database | Independiente | 60 min |

## Práctica técnica · 18 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RT-265 · Las dos caras de una corrección](../practicas/RT-265.md) | SQL Server o PostgreSQL | Independiente | 55 min |
| [RT-266 · Un tope por día o un tope al mes](../practicas/RT-266.md) | Excel | Semiguiada | 40 min |
| [RT-267 · Diez kWh de margen](../practicas/RT-267.md) | Python | Exploratoria | 50 min |
| [RT-268 · El porcentaje que no suma cien](../practicas/RT-268.md) | Power BI | Independiente | 45 min |
| [RT-269 · Una sola versión antes del cruce](../practicas/RT-269.md) | PySpark o SQL | Semiguiada | 55 min |
| [RT-270 · Los casos que nunca tuvieron respuesta](../practicas/RT-270.md) | SQL Server o PostgreSQL | Semiguiada | 40 min |
| [RT-271 · La espera que nueve de cada diez no superan](../practicas/RT-271.md) | Excel | Independiente | 50 min |
| [RT-272 · El tablero celebra, las dos colas protestan](../practicas/RT-272.md) | Power BI | Exploratoria | 55 min |
| [RT-273 · ¿Y si llegaran las mismas consultas?](../practicas/RT-273.md) | Python | Independiente | 60 min |
| [RT-274 · Volvió justo al día siguiente](../practicas/RT-274.md) | SQL Server o PostgreSQL | Independiente | 45 min |
| [RT-275 · El costo de responder dos veces](../practicas/RT-275.md) | Python | Semiguiada | 45 min |
| [RT-276 · El minuto que más cuesta](../practicas/RT-276.md) | Excel | Semiguiada | 45 min |
| [RT-277 · Dos compromisos, una población comparable](../practicas/RT-277.md) | Power BI | Independiente | 55 min |
| [RT-278 · El saldo de pendientes a medianoche](../practicas/RT-278.md) | SQL Server o PostgreSQL | Independiente | 55 min |
| [RT-279 · La cola entre dos fotografías](../practicas/RT-279.md) | Python | Exploratoria | 60 min |
| [MP-045 · Tres contratos de energía y un solo presupuesto](../practicas/MP-045.md) | Python y Excel | Exploratoria | 2–3 h |
| [MP-046 · ¿Cuánto cambia la conclusión si cambia la mezcla?](../practicas/MP-046.md) | Python y Power BI | Independiente | 2–3 h |
| [MP-047 · La sala de control de primera respuesta](../practicas/MP-047.md) | SQL y Power BI | Independiente | 3–4 h |

## Formación analítica · 20 actividades

| Actividad | Herramienta o área | Modalidad | Tiempo |
|---|---|---|---:|
| [RA-076 · ¿Ventas del mes o historial de versiones?](../practicas/RA-076.md) | Razonamiento | Independiente | 20 min |
| [RA-077 · Una lectura anulada no es un día nublado](../practicas/RA-077.md) | Razonamiento | Exploratoria | 25 min |
| [RA-078 · ¿Qué prueba realmente una ejecución verde?](../practicas/RA-078.md) | Razonamiento | Independiente | 20 min |
| [RA-079 · Tres consultas al filo del cierre](../practicas/RA-079.md) | Razonamiento | Semiguiada | 20 min |
| [RA-080 · El minuto treinta también cuenta](../practicas/RA-080.md) | Razonamiento | Independiente | 20 min |
| [RA-081 · Promediar a quien nunca respondió](../practicas/RA-081.md) | Razonamiento | Exploratoria | 25 min |
| [RA-082 · ¿Responder pronto evita otro contacto?](../practicas/RA-082.md) | Razonamiento | Exploratoria | 30 min |
| [CN-109 · La factura que pide otra firma](../practicas/CN-109.md) | Herramienta libre | Independiente | 40 min |
| [CN-110 · Un presupuesto para ampliar el cupo](../practicas/CN-110.md) | Herramienta libre | Exploratoria | 50 min |
| [CN-111 · Una visita técnica para tres regiones](../practicas/CN-111.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-112 · El mapa de cobertura del regulador ficticio](../practicas/CN-112.md) | Herramienta libre | Independiente | 35 min |
| [CN-113 · Un bono para el equipo de atención](../practicas/CN-113.md) | Herramienta libre | Exploratoria | 40 min |
| [CN-114 · La promesa que cuesta S/ 600](../practicas/CN-114.md) | Herramienta libre | Independiente | 45 min |
| [CN-115 · Cuántas horas reservar para los retornos](../practicas/CN-115.md) | Herramienta libre | Semiguiada | 40 min |
| [CN-116 · Un indicador amarillo para cada canal](../practicas/CN-116.md) | Herramienta libre | Exploratoria | 35 min |
| [CN-117 · ¿Cambiar de turno al equipo de refuerzo?](../practicas/CN-117.md) | Herramienta libre | Exploratoria | 45 min |
| [CN-118 · La alerta de las 23:59](../practicas/CN-118.md) | Herramienta libre | Independiente | 40 min |
| [CN-119 · Una campaña para evitar mensajes repetidos](../practicas/CN-119.md) | Herramienta libre | Exploratoria | 50 min |
| [EN-024 · Noventa segundos para explicar la paradoja](../practicas/EN-024.md) | Comunicación analítica | Exploratoria | 20 min |
| [EN-025 · ¿Dónde pondrías un índice?](../practicas/EN-025.md) | SQL Server o PostgreSQL | Independiente | 25 min |

[Guía de práctica](EMPIEZA.md) · [Índice general](../README.md)
