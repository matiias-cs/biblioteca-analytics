import sys
from contextlib import redirect_stdout
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

base = Path(__file__).resolve().parents[2] / "datos" / "csv_18"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Ronda")
    .config("spark.ui.enabled", "false")
    .config("spark.sql.shuffle.partitions", "4")
    .getOrCreate()
)
try:

    def leer(archivo, schema):
        return (
            spark.read.schema(schema)
            .option("header", True)
            .option("enforceSchema", False)
            .csv((base / archivo).as_posix())
        )

    b = leer("bases_ro.csv", "base_id INT, sede_ro STRING, inicial INT, minimo INT")
    v = leer(
        "viajes_ro.csv",
        "viaje INT, sale INT, origen_ro INT, destino_ro INT, enviadas INT, flete_cent INT",
    )
    assert b.select("base_id").distinct().count() == b.count()
    assert v.join(b, v.origen_ro == b.base_id, "left_anti").count() == 0

    def resumen(lookup):
        union = v.join(lookup, v.origen_ro == lookup.base_id)
        with redirect_stdout(sys.stderr):
            union.explain("formatted")
        g = union.groupBy("base_id", "sede_ro").agg(
            F.count("*").alias("viajes"),
            F.sum("enviadas").alias("enviadas"),
            F.sum("flete_cent").alias("flete_cent"),
        )
        return (
            b.select("base_id", "sede_ro")
            .join(g, ["base_id", "sede_ro"], "left")
            .fillna(0)
        )

    normal = resumen(b)
    directo = resumen(F.broadcast(b))
    assert not normal.exceptAll(directo).take(1) and not directo.exceptAll(normal).take(
        1
    )
    tabla = normal.drop("sede_ro").orderBy("base_id")
    print(*tabla.columns, sep=",")
    for fila in tabla.collect():
        print(*fila, sep=",")
finally:
    spark.stop()
