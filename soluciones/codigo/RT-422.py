from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_18"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


personas = leer("personas_tr")
pedidos = leer("pedidos_tr")

import numpy as np

personas["compra"] = personas.persona.isin(pedidos.persona).astype(int)
grupos = [
    g.sort_values("persona").compra.to_numpy()
    for _, g in personas.groupby("canal_tr", sort=True)
]
assert all(len(g) == 400 for g in grupos)
obs = personas.groupby("brazo").compra.sum()
corte = int(obs["Cupon"] - obs["Control"])
rng = np.random.default_rng(18)
diferencias = []
for _ in range(2000):
    cambio = 0
    for g in grupos:
        sorteo = rng.permutation(g)
        cambio += sorteo[:200].sum() - sorteo[200:].sum()
    diferencias.append(cambio)
d = np.array(diferencias)
extremos = (abs(d) >= abs(corte)).sum()
p = (extremos + 1) / (len(d) + 1)
assert round(p, 4) == 0.001
zonas = [(d <= -corte).sum(), (abs(d) < corte).sum(), (d >= corte).sum()]
print(pd.DataFrame({"zona": [1, 2, 3], "ensayos": zonas}).to_csv(index=False), end="")
