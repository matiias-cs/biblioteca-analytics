import sys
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


def medir(t):
    frecuencias = Counter(t.id_libro)
    n = t.id_cesta.nunique()
    pares = Counter()
    for _, g in t.groupby("id_cesta"):
        pares.update(combinations(sorted(g.id_libro), 2))
    return {p: (j, j * n / (frecuencias[p[0]] * frecuencias[p[1]])) for p, j in pares.items()}


desarrollo = medir(u[u.semana <= 8])
candidatos = [p for p, (j, afin) in desarrollo.items() if j >= 80 and afin > 1]
prueba = medir(u[u.semana > 8])
print("par,antes,despues")
for a, b in sorted(candidatos):
    print(f"{a * 100 + b},{desarrollo[a, b][0]},{prueba.get((a, b), (0, 0))[0]}")
for p in sorted(candidatos):
    print("Afinidad", p, desarrollo[p][1], prueba.get(p, (0, 0))[1], file=sys.stderr)
