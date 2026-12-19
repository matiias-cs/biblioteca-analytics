import csv
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

base = Path(__file__).resolve().parents[2] / "datos" / "csv_09"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Entrega09")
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
    p = leer(
        "partidas",
        "id_grupo INT,semana INT,sala STRING,oferta STRING,tamano INT,uso INT,salio INT,minutos INT",
    )
    r = leer(
        "regresos", "id_reserva INT,id_grupo INT,dia_relativo INT,estado STRING,margen INT"
    )
    u = r.where("estado='Usada' AND dia_relativo BETWEEN 1 AND 14").select("id_grupo")
    si = p.join(u, "id_grupo", "left_semi")
    no = p.join(u, "id_grupo", "left_anti")
    assert not si.intersect(no).take(1)
    ambos = si.unionByName(no)
    assert not p.exceptAll(ambos).take(1) and not ambos.exceptAll(p).take(1)
    alterna = p.join(u.distinct(), "id_grupo", "left_semi")
    for plan in (si, alterna):
        plan.explain("formatted")
    assert not si.exceptAll(alterna).take(1) and not alterna.exceptAll(si).take(1)
    t = si.withColumn("volvio", F.lit(1)).unionByName(no.withColumn("volvio", F.lit(0)))
    salida = (
        t.groupBy("sala")
        .agg(
            F.count("*").alias("grupos"),
            F.sum("volvio").alias("vuelven"),
            F.sum(1 - F.col("volvio")).alias("sin_regreso"),
        )
        .orderBy("sala")
    )
    escritor = csv.writer(sys.stdout)
    escritor.writerow(salida.columns)
    escritor.writerows(salida.collect())
finally:
    spark.stop()
