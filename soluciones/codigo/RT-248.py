import sys
from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_11"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


g = leer("giros").merge(leer("destinos"), on="id_destino", validate="many_to_one")
k = pd.read_csv(base / "retornos.csv", usecols=["id_giro"])
r = leer("retornos")
a = g[~g.id_giro.isin(k.id_giro)].copy()
b = g.merge(
    r[["id_giro"]].drop_duplicates(),
    on="id_giro",
    validate="one_to_one",
    indicator=True,
    how="left",
)
assert set(a.id_giro) == set(b.loc[b._merge == "left_only", "id_giro"])
print(
    "Bytes, claves y detalle",
    k.memory_usage(deep=True).sum(),
    r.memory_usage(deep=True).sum(),
    file=sys.stderr,
)
a["vencidas"] = a.enviadas * (a.dia_salida + a.plazo <= 28)
print(
    a.groupby("id_destino")
    .agg(giros=("id_giro", "size"), enviadas=("enviadas", "sum"), vencidas=("vencidas", "sum"))
    .to_csv(),
    end="",
)
