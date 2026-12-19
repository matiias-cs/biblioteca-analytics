from pathlib import Path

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
t["perdida"] = t.neto.lt(0).astype(int)
t["costo_perdida"] = -t.neto.clip(upper=0)
t["ajustado"] = t.neto.clip(lower=0)
assert t.loc[t.neto == 0, "perdida"].sum() == 0
assert t.loc[t.neto < 0, "grupo"].eq("Vale").all()
assert t.loc[t.neto < 0, "tarde"].sum() == 26
a = t.groupby("linea")[["perdida", "costo_perdida", "neto", "ajustado"]].sum()
assert (a.ajustado - a.neto == a.costo_perdida).all()
print(a.to_csv(), end="")
