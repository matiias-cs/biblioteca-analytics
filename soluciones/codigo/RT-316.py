from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_14"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


f = leer("funciones_bu").merge(leer("salas_bu"), on="id_sala", validate="many_to_one")
caja = leer("mov_bu").groupby("id_funcion")[["entradas", "importe_cent"]].sum()
f = f.join(caja, on="id_funcion", validate="one_to_one")
for c in ["entradas", "importe_cent"]:
    f[c] = f[c].fillna(0).astype(int)
f["margen"] = f.importe_cent - f.fijo_cent
neg = f.loc[f.margen < 0].copy()
neg["libres"] = neg.aforo - neg.entradas
neg["faltan"] = (-neg.margen + 499) // 500
neg["viable"] = neg.faltan.le(neg.libres)
neg["inviable"] = ~neg.viable
neg["necesarias"] = neg.faltan.where(neg.viable, 0)
neg["restante"] = (-neg.margen - 500 * neg.libres).clip(lower=0)
assert neg.restante.gt(0).equals(neg.inviable)
print(neg.groupby("viable")[["id_funcion", "faltan", "libres"]].head(1))
imprimir(
    neg.groupby("sala", as_index=False)[
        ["viable", "inviable", "necesarias", "restante"]
    ].sum()
)
