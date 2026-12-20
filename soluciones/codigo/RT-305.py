from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_14"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


m = leer("mov_bu")
assert m.id_mov.is_unique
m["pendientes"] = m.dia_carga.gt(28)
m["al28"] = m.importe_cent.where(~m.pendientes, 0)
t = m.groupby("canal").agg(
    al28=("al28", "sum"),
    final=("importe_cent", "sum"),
    pendientes=("pendientes", "sum"),
)
t["ajuste"] = t.final - t.al28
assert t.ajuste.sum() == m.loc[m.pendientes, "importe_cent"].sum()
print("Ejemplo tardío:", m[m.pendientes].iloc[0].to_dict())
imprimir(t[["al28", "final", "ajuste", "pendientes"]].reset_index())
