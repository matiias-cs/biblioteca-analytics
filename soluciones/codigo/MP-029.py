import sys
from collections import Counter, defaultdict
from functools import lru_cache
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
demanda = f.groupby("id_kit").unidades.sum().reindex(kits, fill_value=0)
nuevo = m.copy()
seleccion = (nuevo.padre == 11) & (nuevo.hijo == 1)
assert seleccion.sum() == 1
nuevo.loc[seleccion, "cantidad"] = 3
segunda = expandir(nuevo)


def presupuesto(matriz):
    falta = (matriz.dot(demanda) - p.stock).clip(lower=0)
    paquetes = (falta + p.paquete - 1) // p.paquete
    return int((paquetes * p.paquete * p.costo).sum())


diferencia = segunda - mat
assert diferencia.drop(index=1).eq(0).all().all()
assert mat.equals(expandir(m))
print("Presupuestos:", presupuesto(mat), presupuesto(segunda), file=sys.stderr)
print(
    pd.DataFrame(
        {"original": mat.loc[1], "nueva": segunda.loc[1], "extra": diferencia.loc[1] * demanda}
    )
    .rename_axis("id_kit")
    .to_csv(),
    end="",
)
