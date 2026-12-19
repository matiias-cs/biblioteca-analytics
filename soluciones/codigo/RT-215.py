import csv
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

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
    a = leer(
        "agenda_v1",
        "folio INT,dia INT,id_sede INT,desde_min INT,minutos INT,soles INT,estado STRING",
    )
    b = leer(
        "agenda_v2",
        "codigo INT,dia INT,oficina INT,inicio_bloque INT,bloques INT,centimos INT,situacion STRING,canal STRING",
    )
    # Para este control bastan identificador, día, inicio y duración.
    x = a.selectExpr(
        "1 AS formato",
        "folio",
        "dia",
        "CAST(desde_min/30 AS INT) AS inicio",
        "CAST(minutos/30 AS INT) AS duracion",
    )
    y = b.selectExpr(
        "2 AS formato",
        "codigo AS folio",
        "dia",
        "bloques AS duracion",
        "inicio_bloque AS inicio",
    )
    bien = x.unionByName(y)
    mal = x.union(y)

    def testigo(df):
        return df.where("formato=2 AND folio=357").select("inicio", "duracion").first()

    assert tuple(testigo(bien)) == (8, 2) and tuple(testigo(mal)) == (2, 8)
    out = (
        bien.groupBy("dia")
        .agg(F.count("*").alias("filas"), F.sum("duracion").alias("solicitados"))
        .orderBy("dia")
    )
    w = csv.writer(sys.stdout)
    w.writerow(out.columns)
    w.writerows(out.collect())
finally:
    spark.stop()
