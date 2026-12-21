from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_18"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


personas = leer("personas_tr")
pedidos = leer("pedidos_tr")


def etapas(personas):
    g = pedidos.groupby("persona").agg(
        pedidos=("pedido_tr", "size"), cupones=("canje_cent", lambda t: t.gt(0).sum())
    )
    x = personas.loc[personas.brazo.eq("Cupon")].merge(
        g, how="left", on="persona", validate="1:1"
    )
    x[["pedidos", "cupones"]] = x[["pedidos", "cupones"]].fillna(0).astype(int)
    if (x.cupones > x.recibido).any():
        raise ValueError("Canje incompatible con la entrega")
    x["etapa"] = "SinCanje"
    x.loc[x.recibido.eq(0), "etapa"] = "SinEntrega"
    x.loc[x.cupones.eq(1), "etapa"] = "Canje"
    x["compran"] = x.pedidos.gt(0)
    return x.groupby("etapa").agg(
        asignados=("persona", "size"),
        compran=("compran", "sum"),
        pedidos=("pedidos", "sum"),
    )


copia = personas.copy()
copia.loc[copia.persona == 13, "recibido"] = 0
try:
    etapas(copia)
except ValueError as error:
    assert "Canje incompatible" in str(error)
else:
    raise AssertionError("El canje imposible pasó el control")
print(etapas(personas).to_csv(), end="")
