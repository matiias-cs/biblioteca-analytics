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


import argparse
from itertools import combinations, pairwise


def posible(grupo):
    orden = sorted(grupo)
    return all(a[1] <= b[0] for a, b in pairwise(orden))


filas = []
for s, d, ap, ci, g in recorrer():
    ultimo = ap
    elegidos = []
    for x in g.sort_values(["b", "reserva_id"]).itertuples():
        vale = x.a >= ultimo
        if vale:
            ultimo = x.b
            elegidos.append((x.a, x.b))
        filas.append(
            [
                s,
                d,
                x.reserva_id,
                int(vale),
                int(not vale),
                (x.b - x.a) * int(vale),
                x.a,
                x.b,
            ]
        )
    assert posible(elegidos)
    if len(g) <= 8:
        pares = list(zip(g.a, g.b))
        optimo = max(
            k
            for k in range(len(g) + 1)
            if any(posible(z) for z in combinations(pares, k))
        )
        assert optimo == len(elegidos)
detalle = pd.DataFrame(
    filas,
    columns=[
        "sala_id",
        "dia",
        "reserva_id",
        "aceptadas",
        "reubicar",
        "minutos",
        "inicio",
        "fin",
    ],
)
assert detalle.reserva_id.nunique() == len(validas) == len(detalle)
print(
    detalle.groupby("sala_id")[["aceptadas", "reubicar", "minutos"]].sum().to_csv(),
    end="",
)
p = argparse.ArgumentParser()
p.add_argument(
    "--salida", type=Path, help="Directorio nuevo para importar tres CSV en Excel"
)
ruta = p.parse_args().salida
if ruta:
    ruta.mkdir(parents=True, exist_ok=False)
    for clave in ["aceptadas", "reubicar"]:
        detalle.loc[detalle[clave] == 1].to_csv(ruta / (clave + ".csv"), index=False)
    reservas.query("a>=b").to_csv(ruta / "excepciones.csv", index=False)
