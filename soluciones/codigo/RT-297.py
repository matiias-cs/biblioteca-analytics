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
s = (
    t.groupby("semana", as_index=False)
    .agg(
        poblacion=("id_unidad", "size"),
        revisadas=("falla", "count"),
        defectos=("falla", "sum"),
        estimadas=("estimadas", "sum"),
    )
    .astype(int)
)
tasas = pd.DataFrame(
    {
        "observada": 100 * s.defectos / s.revisadas,
        "ajustada": 100 * s.estimadas / s.poblacion,
    },
    index=s.index,
)
tasas.index = s.semana
print(tasas.round(2))
print("Ajustada total:", round(100 * s.estimadas.sum() / s.poblacion.sum(), 2))
# Con matplotlib puedes descomentar estas tres líneas para ver las dos series.
# import matplotlib.pyplot as plt
# tasas.plot(marker="o",ylabel="Fallas (%)",ylim=(0,25))
# plt.show()
imprimir(s)
