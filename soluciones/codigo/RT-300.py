from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_13"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


padron = leer("unidades")
pruebas = leer("inspecciones")
assert pruebas.id_unidad.isin(padron.id_unidad).all()
t = padron.merge(pruebas, on="id_unidad", how="left", validate="one_to_one")
factor = t.riesgo.map({"Alto": 2, "Bajo": 10})
assert factor.notna().all()
t["estimadas"] = (t.falla.fillna(0) * factor).astype(int)
s = t.groupby("semana").agg(
    poblacion=("id_unidad", "size"), estimadas=("estimadas", "sum")
)
sin_semana = s.rsub(s.sum(), axis="columns").rename_axis("omitida")
for semana, fila in sin_semana.iterrows():
    resto = t[t.semana != semana]
    assert (len(resto), resto.estimadas.sum()) == (fila.poblacion, fila.estimadas)
print(
    "Tasas al omitir cada semana:",
    (100 * sin_semana.estimadas / sin_semana.poblacion).round(2).to_dict(),
)
imprimir(sin_semana.reset_index())
