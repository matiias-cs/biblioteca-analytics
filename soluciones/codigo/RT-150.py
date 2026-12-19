from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_07"

c = pd.read_csv(datos / "cestas.csv")
d = pd.read_csv(datos / "detalle.csv")
l = pd.read_csv(datos / "libros.csv")
d["netas"] = d.unidades - d.devueltas
u = d.groupby(["id_cesta", "id_libro"], as_index=False).netas.sum()
u = u[u.netas > 0].merge(c, on="id_cesta", validate="many_to_one")


def ranking(f):
    m = f[["id_cesta", "id_libro"]]
    n = m.id_cesta.nunique()
    a = m.groupby("id_libro").size()
    j = m.merge(m, on="id_cesta", suffixes=("_a", "_b"))
    j = j[j.id_libro_a < j.id_libro_b]
    k = j.groupby(["id_libro_a", "id_libro_b"]).size().rename("juntas").reset_index()
    k["lift"] = n * k.juntas / (k.id_libro_a.map(a) * k.id_libro_b.map(a))
    return k.sort_values(["lift", "id_libro_a", "id_libro_b"], ascending=[False, True, True])


antes = ranking(u[u.semana <= 8])
ganador = antes[antes.juntas >= 80].iloc[0]
a, b = int(ganador.id_libro_a), int(ganador.id_libro_b)
print("Desarrollo:", ganador.to_dict())
prueba = ranking(u[u.semana > 8])
print("Validacion:", prueba[(prueba.id_libro_a == a) & (prueba.id_libro_b == b)])
banderas = (
    u.assign(marca=1).pivot(index="id_cesta", columns="id_libro", values="marca").fillna(0)
)
res = pd.DataFrame({"base": banderas[a], "juntas": banderas[a] * banderas[b]}).astype(int)
print(res.join(c.set_index("id_cesta").semana).groupby("semana").sum())
