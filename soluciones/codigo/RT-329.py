from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

raiz = Path(__file__).resolve().parents[2]
datos = raiz / "datos" / "csv_15"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Racimo")
    .config("spark.ui.enabled", "false")
    .config("spark.sql.shuffle.partitions", "4")
    .getOrCreate()
)
spark.sparkContext.setLogLevel("ERROR")


def csv(nombre, esquema):
    return (
        spark.read.schema(esquema)
        .option("header", True)
        .option("mode", "FAILFAST")
        .csv((datos / nombre).as_posix())
    )


def conciliar(a, b):
    assert not a.exceptAll(b).take(1)
    assert not b.exceptAll(a).take(1)


bandejas = csv(
    "bandejas_ra.csv",
    "id_envio INT, posicion INT, codigo STRING, variedad STRING, unidad STRING, lectura STRING, tara_g INT",
)
envios = csv("envios_ra.csv", "id_envio INT, dia INT, id_finca INT, lote INT")

archivos = [
    p.as_posix()
    for p in sorted((raiz / "azure" / "15" / "entrada").glob("lote=*/envios.jsonl"))
]
datos_json = (
    spark.read.schema(
        "id_envio INT, dia INT, id_finca INT, lote INT, bandejas ARRAY<STRUCT<codigo:STRING,variedad:STRING,unidad:STRING,lectura:STRING,tara_g:INT>>"
    )
    .option("mode", "FAILFAST")
    .json(archivos)
)
cabeceras = datos_json.drop("bandejas")
expandido = datos_json.select(
    "lote", "id_envio", F.posexplode_outer("bandejas").alias("pos", "item")
)
detalle = expandido.where(F.col("pos").isNotNull()).select(
    "id_envio", (F.col("pos") + 1).alias("posicion"), "item.*"
)
conciliar(cabeceras.select(*envios.columns), envios)
conciliar(detalle.select(*bandejas.columns), bandejas)
detalle.explain("formatted")
detalle.select("id_envio", "posicion").explain("formatted")
resumen = (
    expandido.groupBy("lote")
    .agg(
        F.count("*").alias("expansion"),
        F.sum(F.col("pos").isNull().cast("int")).alias("sinteticas"),
        F.count("pos").alias("bandejas"),
    )
    .orderBy("lote")
)
resumen.show()
spark.stop()
