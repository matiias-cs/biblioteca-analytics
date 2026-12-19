import csv
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

base = Path(__file__).resolve().parents[2] / "datos" / "csv_11"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Entrega11")
    .config("spark.ui.enabled", "false")
    .config("spark.sql.shuffle.partitions", "4")
    .getOrCreate()
)
spark.sparkContext.setLogLevel("ERROR")


def leer(n, esq):
    return (
        spark.read.schema(esq)
        .option("header", True)
        .option("enforceSchema", False)
        .option("mode", "FAILFAST")
        .csv((base / (n + ".csv")).as_uri())
    )


try:
    c = (
        leer(
            "cotiza",
            "id_cot INT,dia INT,canal STRING,linea INT,lista INT,costo INT,grupo STRING",
        )
        .where("dia<=37")
        .select("id_cot", "linea", "grupo", "lista", "costo")
    )
    a = leer("confirmadas", "id_cot INT,acepta INT,despacho INT").select("id_cot", "acepta")
    for origen in (c, a):
        assert origen.groupBy("id_cot").count().where("count>1").count() == 0
    j = c.join(a, "id_cot", "left")
    val = F.when(F.col("grupo") == "Vale", 12).otherwise(0)
    j = j.withColumn(
        "clave", F.concat_ws("-", F.col("linea").cast("string"), F.col("grupo"))
    ).withColumn(
        "margen",
        F.when(F.col("acepta").isNotNull(), F.col("lista") - F.col("costo") - val).otherwise(
            0
        ),
    )
    salida = (
        j.groupBy("clave")
        .agg(
            F.count("*").alias("cotizaciones"),
            F.count("acepta").alias("aceptadas"),
            F.sum("margen").alias("margen"),
        )
        .orderBy("clave")
    )
    salida.explain()
    w = csv.writer(sys.stdout)
    w.writerow(salida.columns)
    w.writerows(salida.collect())
finally:
    spark.stop()
