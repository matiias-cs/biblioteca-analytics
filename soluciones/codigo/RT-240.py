from itertools import product
from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_11"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


c = leer("copias").query("corrida=='C'").sort_values("semana")
finales = [0, 0]
print("semana,espacio,inicio,fin")
for r in c.itertuples():
    elegido = finales.index(min(finales))
    inicio = finales[elegido]
    finales[elegido] += r.segundos
    print(r.semana, elegido + 1, inicio, finales[elegido], sep=",")
trabajo = c.segundos.tolist()
opciones = [sum(t for t, lado in zip(trabajo, m) if lado) for m in product([0, 1], repeat=4)]
assert min(max(s, sum(trabajo) - s) for s in opciones) == 51
