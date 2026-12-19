import sys
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_08"

a = pd.read_csv(datos / "articulos.csv").set_index("id_item", verify_integrity=True)
m = pd.read_csv(datos / "montaje.csv")
e = pd.read_csv(datos / "encargos.csv")
f = e[e.estado == "Firme"]
p = a[a.clase == "Pieza"]
kits = list(a.index[a.clase == "Kit"])


def expandir(m):
    hijos = defaultdict(list)
    assert not m.duplicated(["padre", "hijo"]).any()
    for padre, hijo, n in m.itertuples(index=False, name=None):
        if padre not in a.index or hijo not in a.index or n <= 0 or padre in p.index:
            raise ValueError("Arista incorrecta")
        hijos[padre].append((hijo, n))
    pila = []

    @lru_cache(None)
    def receta(i):
        if i in pila:
            raise ValueError(f"Ciclo en {pila + [i]}")
        if i in p.index:
            return Counter({i: 1})
        if not hijos[i]:
            raise ValueError("Módulo o kit sin componentes")
        pila.append(i)
        piezas = Counter()
        for j, cant in hijos[i]:
            for item, n in receta(j).items():
                piezas[item] += cant * n
        pila.pop()
        return piezas

    for i in a.index:
        receta(i)
    return (
        pd.DataFrame({i: receta(i) for i in kits})
        .fillna(0)
        .astype(int)
        .reindex(p.index, fill_value=0)
    )


mat = expandir(m)
margen = a.loc[kits, "precio"] - mat.T.dot(p.costo)
demanda = f.groupby("id_kit").unidades.sum().reindex(kits, fill_value=0)
requisitos = mat.to_numpy().tolist()
limites = p.stock.tolist()
valores = margen.tolist()
mejor = None
volumen = None
factibles = 0
for x, y, z in product(*(range(int(d) + 1) for d in demanda)):
    if any(r[0] * x + r[1] * y + r[2] * z > lim for r, lim in zip(requisitos, limites)):
        continue
    factibles += 1
    aporte = x * valores[0] + y * valores[1] + z * valores[2]
    primera = (aporte, x + y + z, x, y, z)
    segunda = (x + y + z, aporte, x, y, z)
    if mejor is None or primera > mejor:
        mejor = primera
    if volumen is None or segunda > volumen:
        volumen = segunda
print("Factibles", factibles, "Aporte", mejor, "Volumen", volumen, file=sys.stderr)
uso = mat.dot(pd.Series(mejor[2:], index=kits))
print(pd.DataFrame({"uso": uso, "saldo": p.stock - uso}).to_csv(), end="")
