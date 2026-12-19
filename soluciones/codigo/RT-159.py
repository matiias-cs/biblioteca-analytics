from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_07"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Practica07")
    .config("spark.ui.enabled", "false")
    .config("spark.sql.shuffle.partitions", "4")
    .getOrCreate()
)
spark.sparkContext.setLogLevel("ERROR")


def leer(nombre, esquema):
    return (
        spark.read.schema(esquema)
        .option("header", True)
        .option("enforceSchema", False)
        .option("mode", "FAILFAST")
        .csv((datos / (nombre + ".csv")).as_uri())
    )


try:
    r = leer(
        "recargas",
        "id_sesion INT, id_socio INT, dia INT, punto STRING, kwh INT, cobrado_cent INT",
    )
    h = leer("vigencias", "id_socio INT, dia_inicio INT, dia_fin INT, nivel STRING")
    p = leer("planes", "nivel STRING, fijo_cent INT, kwh_cent INT")

    def cierre(sesiones):
        coincidencias = (
            sesiones.join(h, "id_socio")
            .filter((F.col("dia") >= F.col("dia_inicio")) & (F.col("dia") < F.col("dia_fin")))
            .join(p, "nivel")
        )
        dif = F.col("cobrado_cent") - F.col("fijo_cent") - F.col("kwh") * F.col("kwh_cent")
        return coincidencias.withColumn("dif", dif)

    temprano = cierre(r.filter(F.col("dia") >= 51))
    tardio = cierre(r).filter(F.col("dia") >= 51)
    assert temprano.count() == temprano.select("id_sesion").distinct().count() == 665
    assert not temprano.exceptAll(tardio).take(1) and not tardio.exceptAll(temprano).take(1)
    for df in (temprano, tardio):
        df.explain("formatted")
    (
        temprano.groupBy("punto")
        .agg(F.count("*").alias("sesiones"), F.sum(F.abs("dif")).alias("absoluto"))
        .orderBy("punto")
        .show()
    )
finally:
    spark.stop()
