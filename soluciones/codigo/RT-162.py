import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_08"

a = pd.read_csv(datos / "articulos.csv").set_index("id_item", verify_integrity=True)
m = pd.read_csv(datos / "montaje.csv")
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
assert mat.equals(expandir(m.sample(frac=1, random_state=8)))
for fila in [(11, 13, 1), (12, 999, 1)]:
    try:
        expandir(pd.concat([m, pd.DataFrame([fila], columns=m.columns)]))
    except ValueError as error:
        print(error, file=sys.stderr)
    else:
        raise AssertionError("Se aceptó una estructura incorrecta")
print(mat.rename(columns={21: "rana", 22: "lince", 23: "buho"}).to_csv(), end="")
