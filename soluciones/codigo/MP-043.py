import sys
from pathlib import Path

import numpy as np
import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_11"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


t = (
    leer("cotiza")
    .merge(leer("impresos"), on="linea", validate="many_to_one")
    .merge(leer("confirmadas"), on="id_cot", how="left", validate="one_to_one")
    .fillna(0)
)
t["aceptadas"] = t.acepta.gt(0).astype(int)
t["margen"] = t.aceptadas * (t.lista - t.costo - 12 * t.grupo.eq("Vale"))
t["limite"] = t.acepta + t.plazo
t["exigible"] = t.aceptadas * t.limite.le(42)
t["tarde"] = t.exigible * ((t.despacho == 0) | (t.despacho > t.limite))
t["penal"] = t.tarde * t.penalidad
t["neto"] = t.margen - t.penal


m = t[t.dia <= 37].sort_values("id_cot")
a, b = [m.loc[m.grupo == g, "margen"].to_numpy() for g in ["Base", "Vale"]]
rng = np.random.default_rng(11043)
resultados = []
for _ in range(2000):
    ma = rng.choice(a, size=len(a), replace=True).mean()
    mb = rng.choice(b, size=len(b), replace=True).mean()
    resultados.append(mb - ma)
print(
    "Diferencia y percentiles 2.5 y 97.5",
    b.mean() - a.mean(),
    np.quantile(resultados, [0.025, 0.975]),
    file=sys.stderr,
)
print(
    m.groupby("grupo").agg(cotizaciones=("id_cot", "size"), margen=("margen", "sum")).to_csv(),
    end="",
)
