from pathlib import Path
from tempfile import TemporaryDirectory

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

raiz = Path(__file__).resolve().parents[2]
datos = raiz / "datos" / "csv_15"
spark = (
    SparkSession.builder.master("local[2]")
    .appName("Racimo")
    .config("spark.ui.enabled", "false")
    .config("spark.sql.shuffle.partitions", "4")
    .getOrCreate()
)
spark.sparkContext.setLogLevel("ERROR")


def csv(nombre, esquema):
    return (
        spark.read.schema(esquema)
        .option("header", True)
        .option("mode", "FAILFAST")
        .csv((datos / nombre).as_posix())
    )


def conciliar(a, b):
    assert not a.exceptAll(b).take(1)
    assert not b.exceptAll(a).take(1)


bandejas = csv(
    "bandejas_ra.csv",
    "id_envio INT, posicion INT, codigo STRING, variedad STRING, unidad STRING, lectura STRING, tara_g INT",
)
envios = csv("envios_ra.csv", "id_envio INT, dia INT, id_finca INT, lote INT")


detalle = bandejas.join(envios.select("id_envio", "lote"), "id_envio")
with TemporaryDirectory() as carpeta:
    variantes = []
    for nombre in ["simple", "por_lote"]:
        ruta = Path(carpeta) / nombre
        escritor = detalle.write
        if nombre == "por_lote":
            escritor = escritor.partitionBy("lote")
        escritor.parquet(ruta.as_posix())
        print(nombre, len(list(ruta.rglob("*.parquet"))), "archivos Parquet")
        consulta = (
            spark.read.parquet(ruta.as_posix())
            .where(F.col("lote") == 3)
            .select(*detalle.columns)
        )
        consulta.explain("formatted")
        variantes.append(consulta)
    conciliar(*variantes)
    conciliar(variantes[0], detalle.where(F.col("lote") == 3))
detalle.groupBy("lote").agg(
    F.count("*").alias("bandejas"),
    F.countDistinct("id_envio").alias("con_detalle"),
    F.sum((F.col("unidad") == "kg").cast("int")).alias("kg"),
).orderBy("lote").show()
spark.stop()
