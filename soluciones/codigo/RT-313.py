import csv
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def calcular(spark):
    datos = Path(__file__).resolve().parents[2] / "datos" / "csv_14"

    def leer(nombre, esquema):
        return (
            spark.read.options(header=True, mode="FAILFAST", enforceSchema=False)
            .schema(esquema)
            .csv((datos / (nombre + ".csv")).as_posix())
        )

    s = leer("salas_bu", "id_sala INT, sala STRING, aforo INT, fijo_cent INT").select(
        "id_sala", "aforo", "fijo_cent"
    )
    f = leer(
        "funciones_bu",
        "id_funcion INT, dia INT, id_sala INT, turno STRING, pelicula STRING",
    ).select("id_funcion", "id_sala", "pelicula")
    m = leer(
        "mov_bu",
        "id_mov INT, id_funcion INT, dia_carga INT, canal STRING, clase STRING, entradas INT, importe_cent INT",
    )
    caja = m.groupBy("id_funcion").agg(
        F.sum("entradas").alias("entradas"), F.sum("importe_cent").alias("ingreso")
    )

    def plan(salas):
        completo = (
            f.join(salas, "id_sala")
            .join(caja, "id_funcion", "left")
            .fillna(0, subset=["entradas", "ingreso"])
        )
        return completo.groupBy("pelicula").agg(
            F.count("*").alias("funciones"),
            F.sum("aforo").alias("aforo"),
            F.sum("entradas").alias("entradas"),
            F.sum(F.col("ingreso") - F.col("fijo_cent")).alias("margen"),
        )

    auto = plan(s)
    enviado = plan(F.broadcast(s))
    assert not auto.exceptAll(enviado).take(1) and not enviado.exceptAll(auto).take(1)
    for vista in (auto, enviado):
        vista.explain(mode="formatted")
    salida = csv.writer(sys.stdout, lineterminator="\n")
    salida.writerow(auto.columns)
    salida.writerows(auto.orderBy("pelicula").collect())


if __name__ == "__main__":
    spark = (
        SparkSession.builder.master("local[2]")
        .appName("Butaca")
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )
    try:
        calcular(spark)
    finally:
        spark.stop()
