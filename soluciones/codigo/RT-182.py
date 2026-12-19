from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_08"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Practica08")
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
    v = leer("visitas", "id_visita INT, dia INT, fase STRING, modalidad STRING, sala STRING")
    o = leer("opiniones", "id_opinion INT, id_visita INT, minuto INT, nota INT, estado STRING")
    w = Window.partitionBy("id_visita").orderBy(F.desc("minuto"), F.desc("id_opinion"))
    ult = o.withColumn("pos", F.row_number().over(w)).filter(F.col("pos") == 1)
    t = (
        v.join(ult, "id_visita", "left")
        .withColumn("valida", F.when(F.col("estado") == "Enviada", 1).otherwise(0))
        .withColumn("alta", F.when(F.col("nota") >= 4, 1).otherwise(0))
    )
    base = t.withColumn("semana", F.floor((F.col("dia") - 1) / 7).cast("int") + 1)

    def resumen(df, claves):
        return df.groupBy(*claves).agg(
            F.sum("valida").alias("valida"), F.sum("alta").alias("alta")
        )

    directo = resumen(base, ["semana"])
    parcial = resumen(base, ["semana", "sala"])
    combinado = resumen(parcial, ["semana"])
    assert not directo.exceptAll(combinado).take(1) and not combinado.exceptAll(directo).take(
        1
    )
    for df in (directo, combinado):
        df.explain("formatted")
    directo.orderBy("semana").selectExpr("semana", "valida as validas", "alta as altas").show()
finally:
    spark.stop()
