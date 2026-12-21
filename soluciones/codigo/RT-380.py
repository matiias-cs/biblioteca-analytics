from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_17"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


def niveles(activos, arcos):
    pendientes = {i: set() for i in activos.nodo}
    if len(pendientes) != len(activos) or arcos.duplicated().any():
        raise ValueError("Clave duplicada")
    for p, h in arcos.itertuples(index=False, name=None):
        if p not in pendientes or h not in pendientes:
            raise ValueError("Nodo inexistente")
        pendientes[h].add(p)
    resultado = {}
    while pendientes:
        listas = [i for i, v in pendientes.items() if v <= resultado.keys()]
        if not listas:
            raise ValueError("Ciclo. Pendientes", sorted(pendientes))
        for i in listas:
            resultado[i] = 1 + max([resultado[j] for j in pendientes.pop(i)], default=0)
    return pd.DataFrame(sorted(resultado.items()), columns=["nodo", "nivel"])


a = leer("activos_am")
g = leer("arcos_am")
for par in [(12, 1), (99, 2), (1, 4)]:
    copia = g.copy()
    copia.loc[len(copia)] = par
    try:
        niveles(a, copia)
    except ValueError as error:
        if par == (12, 1):
            assert len(error.args[1]) == 8
    else:
        raise AssertionError(par)
resultado = niveles(a, g)
assert niveles(a.sample(frac=1, random_state=17), g).equals(resultado)
print(resultado.to_csv(index=False), end="")
