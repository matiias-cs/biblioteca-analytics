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
    import tempfile
    from time import perf_counter

    with tempfile.TemporaryDirectory() as carpeta:
        base = t.select("id_visita", "fase", "sala", "modalidad", "valida", "alta")
        for nombre, particiones in [("plano", []), ("por_fase", ["fase"])]:
            destino = Path(carpeta) / nombre
            writer = base.write
            if particiones:
                writer = writer.partitionBy(*particiones)
            writer.parquet(destino.as_uri())
            df = spark.read.parquet(destino.as_uri()).select(*base.columns)
            assert df.count() == 4800
            assert not df.exceptAll(base).take(1) and not base.exceptAll(df).take(1)
            files = list(destino.rglob("*.parquet"))
            print(
                nombre, len(files), "archivos", sum(p.stat().st_size for p in files), "bytes"
            )
            filtro = df.filter(F.col("fase") == "Ahora")
            filtro.explain("formatted")
            resumen = (
                filtro.groupBy("sala")
                .agg(
                    F.count("*").alias("visitas"),
                    F.sum("valida").alias("validas"),
                    F.sum("alta").alias("altas"),
                )
                .orderBy("sala")
            )
            resumen.show()
            for _ in range(3):
                tic = perf_counter()
                assert len(resumen.collect()) == 4
                print(nombre, round(1000 * (perf_counter() - tic), 2), "ms")
finally:
    spark.stop()
