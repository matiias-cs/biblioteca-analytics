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
    d = leer(
        "detalle", "id_cesta INT, posicion INT, id_libro INT, unidades INT, devueltas INT"
    )
    c = leer("cestas", "id_cesta INT, semana INT, canal STRING")
    assert d.count() == 5642 and c.count() == 2400
    u = (
        d.groupBy("id_cesta", "id_libro")
        .agg(F.sum(F.col("unidades") - F.col("devueltas")).alias("netas"))
        .filter(F.col("netas") > 0)
    )
    salida = (
        u.join(c, "id_cesta")
        .groupBy("canal")
        .agg(F.count("*").alias("presencias"), F.sum("netas").alias("ejemplares"))
        .orderBy("canal")
    )
    salida.explain("formatted")
    salida.show()
finally:
    spark.stop()
