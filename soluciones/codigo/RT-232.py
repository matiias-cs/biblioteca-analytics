from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_11"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


entradas = base.parents[1] / "azure" / "11" / "entrada"
partes = []
for c in leer("control_lago").itertuples():
    a = pd.read_csv(entradas / c.carpeta / "retornos.csv")
    assert ((a.dia_regreso - 1) // 7 + 1 == c.semana).all()
    assert (len(a), a.aptas.sum(), a.rotas.sum()) == (c.filas, c.aptas, c.rotas)
    partes.append(a.assign(semana=c.semana))
t = pd.concat(partes)


def ordenar(x):
    return x.sort_values("id_retorno").reset_index(drop=True)


assert t.id_retorno.is_unique
pd.testing.assert_frame_equal(ordenar(t.drop(columns="semana")), ordenar(leer("retornos")))
x = t.groupby("semana").agg(
    filas=("id_retorno", "size"), aptas=("aptas", "sum"), rotas=("rotas", "sum")
)
print(x.assign(unidades=x.aptas + x.rotas).to_csv(), end="")
