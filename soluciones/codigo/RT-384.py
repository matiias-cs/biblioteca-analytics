import sys
from contextlib import redirect_stdout
from functools import reduce
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

base = Path(__file__).resolve().parents[2] / "datos" / "csv_17"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Margen")
    .config("spark.ui.enabled", "false")
    .config("spark.sql.shuffle.partitions", "4")
    .getOrCreate()
)
try:
    datos = (
        spark.read.schema(
            "linea_am INT, dia INT, zona_am STRING, producto_am INT, unidades INT, bruto_cent INT, dto_cent INT, unit_cent INT"
        )
        .option("header", True)
        .option("enforceSchema", False)
        .csv((base / "ventas_am.csv").as_posix())
    )
    ventas = datos.withColumn(
        "neto", F.col("bruto_cent") - F.col("dto_cent")
    ).withColumn("costo", F.col("unidades").cast("long") * F.col("unit_cent"))

    def resumir(*campos):
        return ventas.groupBy("producto_am").agg(*[F.sum(c).alias(c) for c in campos])

    def margen(t):
        return t.withColumn("margen", F.col("neto") - F.col("costo"))

    campos = ["unidades", "neto", "costo"]
    unica = margen(resumir(*campos))
    tres = margen(
        reduce(lambda a, b: a.join(b, "producto_am"), [resumir(c) for c in campos])
    )
    with redirect_stdout(sys.stderr):
        unica.explain("formatted")
        tres.explain("formatted")
    assert not unica.exceptAll(tres).take(1) and not tres.exceptAll(unica).take(1)
    print(*unica.columns, sep=",")
    for fila in unica.orderBy("producto_am").collect():
        print(*fila, sep=",")
finally:
    spark.stop()
