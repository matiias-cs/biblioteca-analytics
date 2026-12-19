import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_08"

a = pd.read_csv(datos / "articulos.csv").set_index("id_item", verify_integrity=True)
m = pd.read_csv(datos / "montaje.csv")
e = pd.read_csv(datos / "encargos.csv")
f = e[e.estado == "Firme"].sort_values(["dia", "id_encargo"])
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


def simular(detener):
    saldo = p.stock.copy()
    servidos = []
    for r in f.itertuples():
        uso = mat[r.id_kit] * r.unidades
        if (uso > saldo).any():
            if detener:
                break
            continue
        saldo -= uso
        servidos.append(r.id_encargo)
    assert (saldo >= 0).all()
    t = f[f.id_encargo.isin(servidos)].copy()
    t["aporte"] = t.unidades * t.id_kit.map(margen)
    return t


estricto = simular(True)
flexible = simular(False)
print("Extras:", sorted(set(flexible.id_encargo) - set(estricto.id_encargo)), file=sys.stderr)
print(
    flexible.groupby("id_kit")
    .agg(
        encargos=("id_encargo", "size"), unidades=("unidades", "sum"), aporte=("aporte", "sum")
    )
    .to_csv(),
    end="",
)
