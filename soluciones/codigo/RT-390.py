from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_17"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


turnos = leer("turnos_ta")
reservas = (
    leer("reservas_ta")
    .query("vigente==1")
    .merge(turnos, on=["sala_id", "dia"], validate="m:1")
)
reservas["a"] = reservas[["inicio_ta", "abre"]].max(axis=1)
reservas["b"] = reservas[["fin_ta", "cierra"]].min(axis=1)
validas = reservas.query("a<b")


def recorrer():
    for s, d, a, b in turnos.itertuples(index=False, name=None):
        yield s, d, a, b, validas.loc[(validas.sala_id == s) & (validas.dia == d)]


from itertools import groupby

filas = []
for s, d, ap, ci, g in recorrer():
    tomados = set()
    for a, b in zip(g.a, g.b):
        tomados.update(range(a, b, 10))
    libre = (t not in tomados for t in range(ap, ci, 10))
    rachas = [10 * sum(1 for _ in grupo) for hueco, grupo in groupby(libre) if hueco]
    filas.append((d, sum(rachas), max(rachas, default=0), sum(v // 60 for v in rachas)))
res = pd.DataFrame(filas, columns=["dia", "libres", "mayor", "sesiones"])
assert (res.libres // 60 - res.sesiones).sum() == 71
print(
    res.groupby("dia")
    .agg({"libres": "sum", "mayor": "max", "sesiones": "sum"})
    .to_csv(),
    end="",
)
