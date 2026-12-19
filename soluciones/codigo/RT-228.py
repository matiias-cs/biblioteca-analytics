import csv
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window

base = Path(__file__).resolve().parents[2] / "datos" / "csv_10"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Entrega10")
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
    t = leer(
        "pedidos_flor",
        "flor STRING, dia INT, solicitados INT, vendidos INT, merma INT, saldo INT",
    )
    assert t.groupBy("flor", "dia").count().where("count>1").count() == 0
    w = Window.partitionBy("flor").orderBy("dia").rangeBetween(-6, 0)

    def ventanas(datos):
        return (
            datos.select(
                "flor",
                "dia",
                F.sum("vendidos").over(w).alias("vendidos"),
                F.sum("solicitados").over(w).alias("solicitados"),
                F.count("*").over(w).alias("dias"),
            )
            .where("dias=7")
            .withColumn("tasa", F.col("vendidos") / F.col("solicitados"))
        )

    serie = ventanas(t)
    assert serie.count() == 88
    prueba = t.where("flor<>'Clavel' OR dia<>25")
    assert ventanas(prueba).where("flor='Clavel' AND dia=28").count() == 0
    out = serie.where("dia=28").select("flor", "vendidos", "solicitados").orderBy("flor")
    out.explain()
    w = csv.writer(sys.stdout)
    w.writerow(out.columns)
    w.writerows(out.collect())
finally:
    spark.stop()
