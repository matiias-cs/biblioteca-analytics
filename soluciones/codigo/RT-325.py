import tracemalloc
from pathlib import Path
from statistics import median
from timeit import repeat

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_14"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


t = leer("socios_es").merge(
    leer("bajas_es"), on="id_socio", how="left", validate="one_to_one"
)
t["meses"] = t.mes_baja.fillna(12).astype(int) - t.cohorte + 1
t["baja"] = t.mes_baja.notna()
assert t.meses.gt(0).all()
t = t.merge(leer("planes_es"), on="plan_es", validate="many_to_one")


def duracion():
    a = t.assign(ingreso=t.meses * t.cuota_sol)
    return a.groupby("origen").agg(
        altas=("id_socio", "size"), meses=("meses", "sum"), ingreso=("ingreso", "sum")
    )


def expandir():
    a = t.loc[t.index.repeat(t.meses)].copy()
    a["mes"] = a.cohorte + a.groupby("id_socio").cumcount()
    return a.groupby("origen").agg(
        altas=("id_socio", "nunique"),
        meses=("mes", "size"),
        ingreso=("cuota_sol", "sum"),
    )


pd.testing.assert_frame_equal(duracion(), expandir())
for metodo in (duracion, expandir):
    tiempos = repeat(metodo, number=1, repeat=5)
    tracemalloc.start()
    try:
        salida = metodo()
        _, pico = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    print(
        metodo.__name__,
        round(1000 * median(tiempos), 3),
        "ms de mediana y",
        pico,
        "bytes de pico rastreado",
    )
imprimir(salida.reset_index())
