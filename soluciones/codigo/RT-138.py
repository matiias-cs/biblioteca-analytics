from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_07"

r = pd.read_csv(datos / "recargas.csv")
h = pd.read_csv(datos / "vigencias.csv")
p = pd.read_csv(datos / "planes.csv")


def vigilar(hist):
    z = hist.sort_values(["id_socio", "dia_inicio"]).copy()
    assert set(z.id_socio) == set(range(1, 301))
    assert z.dia_inicio.lt(z.dia_fin).all() and z.nivel.isin(p.nivel).all()
    assert not z.duplicated(["id_socio", "dia_inicio"]).any()
    g = z.groupby("id_socio")
    assert g.dia_inicio.first().eq(1).all() and g.dia_fin.last().eq(61).all()
    z["salto"] = z.dia_inicio - g.dia_fin.shift().fillna(1)
    return z.loc[z.salto != 0, ["id_socio", "dia_inicio", "salto"]]


assert vigilar(h).empty
for fin, salto in [(51, 1), (53, -1)]:
    mod = h.copy()
    mod.loc[(mod.id_socio == 1) & (mod.dia_inicio == 1), "dia_fin"] = fin
    faltas = vigilar(mod)
    assert faltas.salto.tolist() == [salto]
    print(faltas)
cambios = h.groupby("id_socio").size() - 1
print(cambios.value_counts().sort_index().rename_axis("cambios").to_frame("socios"))
