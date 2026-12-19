import csv
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window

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
    basecols = (
        "id_ticket INT, dia_servicio INT, id_local INT, importe INT, costo INT, canal STRING"
    )
    # Bronce conserva la foto base y cada recepción.
    original = leer("lavados", basecols)
    crudo = leer("cambios", "id_fila INT,lote INT,secuencia INT,op STRING," + basecols)
    # Plata deduplica por contenido, verifica la secuencia y aplica las bajas.
    unicos = crudo.drop("id_fila", "lote").distinct()
    assert not unicos.groupBy("secuencia").count().where("count>1").take(1)
    lotes = (
        original.withColumn("secuencia", F.lit(0))
        .withColumn("op", F.lit("I"))
        .unionByName(unicos)
    )
    w = Window.partitionBy("id_ticket").orderBy(F.desc("secuencia"))
    plata = (
        lotes.withColumn("pos", F.row_number().over(w))
        .where("pos=1 AND op!='D'")
        .select(*original.columns)
    )
    # Oro expone el resumen que necesita la tienda.
    oro = (
        plata.groupBy("dia_servicio")
        .agg(
            F.count("*").alias("tickets"),
            F.sum("importe").alias("importe"),
            F.sum(F.col("importe") - F.col("costo")).alias("aporte"),
        )
        .orderBy("dia_servicio")
    )
    oro.explain("formatted")
    tabla = oro.collect()
    assert (
        len(tabla) == 30
        and sum(t.tickets for t in tabla) == 1860
        and sum(t.aporte for t in tabla) == 19495
    )
    salida = csv.writer(sys.stdout)
    salida.writerow(oro.columns)
    salida.writerows(tabla)
finally:
    spark.stop()
