from decimal import Decimal
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_15"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"), dtype={"lectura": "string"})


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


b = leer("bandejas_ra")
e = leer("envios_ra")
t = leer("tarifas_ra")
x = b.merge(e, on="id_envio", validate="many_to_one").merge(
    t, on="variedad", validate="many_to_one"
)
assert len(x) == len(b)
x["nulos"] = x[b.columns].isna().any(axis=1)
# Interpretar el decimal original evita perder gramos al convertir a entero.
unidades = {"kg": 1000, "g": 1}
x["bruto"] = pd.array(
    [
        int(Decimal(v) * unidades[u]) if u in unidades else None
        for v, u in zip(x.lectura, x.unidad)
    ],
    dtype="Int64",
)
x["neto_g"] = x.bruto - x.tara_g.astype("Int64")
fallos = pd.DataFrame(
    {
        "Duplicada": x.duplicated(["id_envio", "codigo"], keep=False),
        "Unidad": ~x.unidad.isin(unidades),
        "SinTara": x.tara_g.isna(),
        "Peso": x.neto_g.le(0).fillna(False).astype(bool),
    }
)
x["rechazos"] = fallos.any(axis=1)
x["multiples"] = fallos.sum(axis=1) > 1
x["motivo"] = fallos.idxmax(axis=1).where(x.rechazos, "Aceptada")

diferencia = x[x.tara_g.isna() & (x.motivo != "SinTara")]
print(diferencia[["id_envio", "posicion", "motivo"]].to_string(index=False))
print("Incidencias", fallos.sum().sum(), "rechazos", x.rechazos.sum())
imprimir(
    x.groupby("lote", as_index=False).agg(
        filas=("codigo", "size"),
        nulos=("nulos", "sum"),
        multiples=("multiples", "sum"),
        rechazos=("rechazos", "sum"),
    )
)
