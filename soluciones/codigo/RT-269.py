from pathlib import Path

from pyspark.sql import SparkSession, Window
from pyspark.sql import functions as F


def calcular(spark):
    datos = Path(__file__).resolve().parents[2] / "datos" / "csv_12"

    def leer(nombre, esquema):
        return (
            spark.read.schema(esquema)
            .options(header=True, mode="FAILFAST", enforceSchema=False)
            .csv((datos / nombre).as_posix())
        )

    r = leer(
        "registro_sol.csv",
        "id_evento INT,lote INT,instante INT,id_planta INT,dia INT,estado STRING,kwh INT",
    ).select("id_evento", "id_planta", "dia", "estado", "kwh")
    p = leer(
        "plantas.csv", "id_planta INT,zona STRING,cupo INT,tarifa_cent INT"
    ).select("id_planta", "cupo")
    claves = ["id_planta", "dia"]
    w = Window.partitionBy(*claves).orderBy(F.desc("id_evento"))
    a = r.withColumn("n", F.row_number().over(w)).filter("n=1").drop("n")
    ids = r.groupBy(*claves).agg(F.max("id_evento").alias("id_evento"))
    b = r.join(ids, claves + ["id_evento"]).select(*a.columns)
    assert not a.exceptAll(b).take(1) and not b.exceptAll(a).take(1)
    a.explain()
    b.explain()
    fin = a.join(p, "id_planta").withColumn("semana", F.expr("1 + ((dia-1) DIV 7)"))
    fin = fin.withColumn("pagables", F.least("kwh", "cupo"))
    resultado = (
        fin.groupBy("semana")
        .agg(
            F.sum((F.col("estado") == "Valida").cast("int")).alias("vigentes"),
            F.sum("pagables").alias("pagables"),
            F.sum(F.col("kwh") - F.col("pagables")).alias("recorte"),
        )
        .orderBy("semana")
    )
    return [list(t) for t in resultado.collect()]


if __name__ == "__main__":
    spark = (
        SparkSession.builder.master("local[2]")
        .appName("Solana")
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )
    try:
        print(calcular(spark))
    finally:
        spark.stop()
