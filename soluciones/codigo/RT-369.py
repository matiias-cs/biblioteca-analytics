from pathlib import Path

import pandas as pd

carpeta = Path(__file__).resolve().parents[2] / "datos" / "csv_16"


def leer(nombre):
    return pd.read_csv(carpeta / (nombre + "_rp.csv"), keep_default_na=False)


def elegir(partes, caja):
    totales = caja.groupby("orden", as_index=False).abono_cent.sum()
    x = partes.merge(totales, how="left", validate="one_to_one", on="orden")
    x["deuda"] = (x.bruto_cent - x.abono_cent.fillna(0)).clip(lower=0).astype(int)
    seleccion = (
        x[x.deuda > 0]
        .sort_values(["semana", "deuda", "orden"], ascending=[True, False, True])
        .groupby("semana")
        .head(5)
    )
    return seleccion.reset_index(drop=True), x.deuda.sum()


partes = leer("partes")
caja = leer("depositos")
lista, total = elegir(partes, caja)
pd.testing.assert_frame_equal(
    lista,
    elegir(partes.sample(frac=1, random_state=4), caja.sample(frac=1, random_state=6))[
        0
    ],
)
print(lista[["semana", "orden", "deuda"]].to_string(index=False))
print("Cobertura", lista.deuda.sum() / total)
print(
    lista.groupby("semana", as_index=False)
    .agg(
        elegidas=("orden", "size"),
        recuperable=("deuda", "sum"),
        primera=("orden", "first"),
    )
    .to_csv(index=False),
    end="",
)
