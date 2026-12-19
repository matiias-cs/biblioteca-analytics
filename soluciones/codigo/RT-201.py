import sys
from pathlib import Path

import numpy as np
import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_09"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


p = leer("partidas")
r = leer("regresos")


def por_grupo(p, r, dias=14):
    assert p.id_grupo.is_unique and r.id_reserva.is_unique
    usadas = r[r.estado.eq("Usada") & r.dia_relativo.between(1, dias)]
    g = usadas.groupby("id_grupo").agg(
        reservas=("id_reserva", "size"), margen=("margen", "sum")
    )
    u = p.join(g, on="id_grupo", validate="one_to_one")
    u[["reservas", "margen"]] = u[["reservas", "margen"]].fillna(0).astype(int)
    u["volvio"] = u.reservas.gt(0).astype(int)
    u["neto"] = u.margen - 4 * u.oferta.eq("Pista").astype(int)
    return u


u = por_grupo(p, r)
g = u.groupby(["sala", "semana", "oferta"]).volvio
assert len(g.size()) == 24 and g.size().eq(50).all()
t = g.sum().unstack().sort_index()
exitos = t.sum(axis=1).to_numpy()
observado = int((t.Pista - t.Base).sum())
rng = np.random.default_rng(91)
# Cada columna reproduce un sorteo de 50 entre los 100 grupos de un bloque.
sim = rng.hypergeometric(exitos, 100 - exitos, 50, size=(9999, len(exitos)))
diferencias = 2 * sim.sum(axis=1) - exitos.sum()
prob = (1 + np.count_nonzero(abs(diferencias) >= abs(observado))) / 10000
print("Diferencia y proporción bilateral:", observado, prob, file=sys.stderr)
v = t.reset_index()
v["clave"] = v.sala + "-" + v.semana.astype(str)
v["diferencia"] = v.Pista - v.Base
print(
    v.rename(columns=str.lower)[["clave", "base", "pista", "diferencia"]].to_csv(index=False),
    end="",
)
