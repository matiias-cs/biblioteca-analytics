import csv
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def calcular(spark):
    datos = Path(__file__).resolve().parents[2] / "datos" / "csv_13"

    def leer(nombre, esquema):
        return (
            spark.read.options(header=True, mode="FAILFAST", enforceSchema=False)
            .schema(esquema)
            .csv((datos / (nombre + ".csv")).as_posix())
        )

    r = leer("recorridos", "id_ruta INT, dia INT, tramo STRING, fijo_cent INT").select(
        "id_ruta", "tramo", "fijo_cent"
    )
    b = leer(
        "bultos", "id_bulto INT, id_ruta INT, cuenta_mu STRING, kg INT, flete_cent INT"
    ).select("id_ruta", "flete_cent")
    p = leer("peajes", "id_peaje INT, id_ruta INT, peaje_cent INT").select(
        "id_ruta", "peaje_cent"
    )

    def agregar(t, clave, nombre, importe, suma):
        return t.groupBy(clave).agg(
            F.count("*").alias(nombre), F.sum(importe).alias(suma)
        )

    # A. Dos resúmenes por viaje y una unión que conserva los vacíos.
    cargas = agregar(b, "id_ruta", "bultos", "flete_cent", "ingreso")
    cobros = agregar(p, "id_ruta", "peajes", "peaje_cent", "tasas")
    viajes = r.join(cargas, "id_ruta", "left").join(cobros, "id_ruta", "left").fillna(0)
    a = viajes.groupBy("tramo").agg(
        F.count("*").alias("rutas"),
        *[
            F.sum(k).alias(k)
            for k in ["bultos", "peajes", "fijo_cent", "tasas", "ingreso"]
        ],
    )
    # B. Cada hecho sube al tramo por separado.
    mapa = r.select("id_ruta", "tramo")
    cargas = agregar(
        b.join(mapa, "id_ruta"), "tramo", "bultos", "flete_cent", "ingreso"
    )
    cobros = agregar(p.join(mapa, "id_ruta"), "tramo", "peajes", "peaje_cent", "tasas")
    otro = (
        agregar(r, "tramo", "rutas", "fijo_cent", "fijo_cent")
        .join(cargas, "tramo", "left")
        .join(cobros, "tramo", "left")
        .fillna(0)
    )

    def final(t):
        return (
            t.withColumn("costo", F.col("fijo_cent") + F.col("tasas"))
            .withColumn("margen", F.col("ingreso") - F.col("costo"))
            .select("tramo", "rutas", "bultos", "peajes", "costo", "margen")
        )

    a, otro = final(a), final(otro)
    a.explain()
    otro.explain()
    assert not a.exceptAll(otro).take(1) and not otro.exceptAll(a).take(1)
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(a.columns)
    out.writerows(a.orderBy("tramo").collect())


if __name__ == "__main__":
    spark = (
        SparkSession.builder.master("local[2]")
        .appName("Muelle")
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )
    try:
        calcular(spark)
    finally:
        spark.stop()
