from pathlib import Path

import numpy as np
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_14"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


t = leer("socios_es").merge(
    leer("bajas_es"), on="id_socio", how="left", validate="one_to_one"
)
t["meses"] = t.mes_baja.fillna(12).astype(int) - t.cohorte + 1
t["baja"] = t.mes_baja.notna()
assert t.meses.gt(0).all()
t = t.loc[t.cohorte <= 10].copy()
t["retenido"] = ~(t.baja & t.meses.le(3))
claves = ["cohorte", "origen", "grupo"]
assert t.groupby(claves).size().eq(20).all()
r = t.groupby(claves).retenido.sum().unstack("grupo").sort_index()
assert len(r) == 30
brecha = r.Guia - r.Control
r["mas"] = brecha.gt(0)
r["igual"] = brecha.eq(0)
r["menos"] = brecha.lt(0)
total = (r.Guia + r.Control).to_numpy(dtype=int)
rng = np.random.default_rng(14)
ensayos = 20000
# En cada bloque sorteamos los retenidos que terminarían asignados a Guia.
simuladas = rng.hypergeometric(total, 40 - total, 20, size=(ensayos, len(total))).sum(
    axis=1
)
diferencias = 2 * simuladas - total.sum()
extremos = (np.abs(diferencias) >= abs(brecha.sum())).sum()
print("Diferencia en puntos:", 100 * brecha.sum() / 600)
print("Proporción bilateral:", (extremos + 1) / (ensayos + 1))
print(
    "Cuantiles de las diferencias en puntos:",
    np.quantile(diferencias / 6, [0.025, 0.5, 0.975]),
)
imprimir(r.groupby("origen")[["mas", "igual", "menos"]].sum().reset_index())
