from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_07"

c = pd.read_csv(datos / "cestas.csv")
d = pd.read_csv(datos / "detalle.csv")
l = pd.read_csv(datos / "libros.csv")
d["netas"] = d.unidades - d.devueltas
u = d.groupby(["id_cesta", "id_libro"], as_index=False).netas.sum()
u = u[u.netas > 0].merge(c, on="id_cesta", validate="many_to_one")


def medir(tabla):
    a = set(tabla.loc[tabla.id_libro == 1, "id_cesta"])
    b = set(tabla.loc[tabla.id_libro == 2, "id_cesta"])
    return a & b


bruto = medir(d)
neto = medir(u)
assert neto <= bruto
perdidas = c[c.id_cesta.isin(bruto - neto)].copy()
for libro in [1, 2]:
    perdidas["falta" + str(libro)] = ~perdidas.id_cesta.isin(
        u.loc[u.id_libro == libro, "id_cesta"]
    )
assert (perdidas.falta1 | perdidas.falta2).all()
print(perdidas.groupby(["falta1", "falta2"]).size())
print(perdidas.groupby("canal").size())
