"""Resumen y verificación del particionado. El directorio de prueba se limpia al terminar."""

import sys
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

base = Path(__file__).resolve().parents[2] / "datos" / "csv_19"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Bambu")
    .config("spark.sql.shuffle.partitions", "4")
    .config("spark.ui.enabled", "false")
    .getOrCreate()
)
try:

    def cargar(nombre, campos):
        esquema = ", ".join(f"{campo} INT" for campo in campos.split())
        return (
            spark.read.schema(esquema)
            .options(header=True, enforceSchema=False, mode="FAILFAST")
            .csv((base / (nombre + ".csv")).as_posix())
        )

    cocina = cargar("cocina_ba", "dia local_ba plato oferta demanda hechas devueltas")
    precios = cargar("platos_ba", "plato precio coste rescate")
    assert (
        cocina.select("dia", "local_ba", "plato").distinct().count()
        == cocina.count()
        == 560
    )
    assert precios.select("plato").distinct().count() == precios.count() == 4
    detalle = (
        cocina.join(F.broadcast(precios), "plato")
        .withColumn("semana", F.expr("CAST(FLOOR((dia-1)/7) AS INT)+1"))
        .withColumn("servidas", F.least("hechas", "demanda"))
        .withColumn("sobran", F.expr("hechas-servidas"))
        .withColumn(
            "aporte",
            F.expr(
                "(servidas-devueltas)*(precio-2*oferta)+sobran*rescate-hechas*coste"
            ),
        )
    )
    assert detalle.count() == 560

    def resumen(x):
        return x.groupBy("semana").agg(
            *[F.sum(k).alias(k) for k in ["hechas", "servidas", "sobran", "aporte"]]
        )

    original = resumen(detalle)
    with TemporaryDirectory() as tmp:
        ruta = (Path(tmp) / "por_semana").as_posix()
        detalle.write.partitionBy("semana").parquet(ruta)
        prueba = spark.read.parquet(ruta).filter("semana=4")
        with redirect_stdout(sys.stderr):
            prueba.explain("formatted")
        assert prueba.count() == 140
        a, b = resumen(prueba), original.filter("semana=4")
        assert not a.exceptAll(b).take(1) and not b.exceptAll(a).take(1)
    print(*original.columns, sep=",")
    for fila in original.orderBy("semana").collect():
        print(*fila, sep=",")
finally:
    spark.stop()
