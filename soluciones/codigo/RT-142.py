from collections import Counter
from itertools import combinations
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_07"

c = pd.read_csv(datos / "cestas.csv")
d = pd.read_csv(datos / "detalle.csv")
l = pd.read_csv(datos / "libros.csv")
d["netas"] = d.unidades - d.devueltas
u = d.groupby(["id_cesta", "id_libro"], as_index=False).netas.sum()
u = u[u.netas > 0].merge(c, on="id_cesta", validate="many_to_one")


def contar(presencia):
    pares = Counter()
    por_cesta = presencia.groupby("id_cesta").id_libro
    for _, libros in por_cesta:
        pares.update(combinations(sorted(set(libros)), 2))
    return pares


pares = contar(u)
assert pares == contar(u.sample(frac=1, random_state=3))
k = u.groupby("id_cesta").size()
assert sum(pares.values()) == (k * (k - 1) // 2).sum()
print(pares.most_common(3))
print(
    c.join(k.rename("titulos"), on="id_cesta")
    .titulos.fillna(0)
    .astype(int)
    .value_counts()
    .sort_index()
    .rename_axis("titulos")
    .to_frame("cestas")
)
