from pathlib import Path
from statistics import median
from timeit import repeat

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_07"

r = pd.read_csv(datos / "recargas.csv")
h = pd.read_csv(datos / "vigencias.csv")
p = pd.read_csv(datos / "planes.csv")


def unir(r, h):
    t = r.merge(h, on="id_socio")
    t = t[(t.dia >= t.dia_inicio) & (t.dia < t.dia_fin)].copy()
    assert t.id_sesion.is_unique and set(t.id_sesion) == set(r.id_sesion)
    return t


def auditar(r, h):
    t = unir(r, h).merge(p, on="nivel", validate="many_to_one", how="left")
    assert t.kwh_cent.notna().all()
    t["esperado"] = t.fijo_cent + t.kwh * t.kwh_cent
    t["dif"] = t.cobrado_cent - t.esperado
    t["exceso"] = t.dif.clip(lower=0)
    t["defecto"] = (-t.dif).clip(lower=0)
    return t


def intervalos():
    return unir(r, h)[["id_sesion", "nivel"]].sort_values("id_sesion").reset_index(drop=True)


def ultimo_inicio():
    z = h.sort_values(["id_socio", "dia_inicio"])
    assert z.dia_inicio.lt(z.dia_fin).all()
    assert (z.groupby("id_socio").dia_fin.shift().fillna(1) == z.dia_inicio).all()
    t = pd.merge_asof(
        r.sort_values("dia"),
        h.sort_values("dia_inicio"),
        by="id_socio",
        left_on="dia",
        right_on="dia_inicio",
        direction="backward",
        allow_exact_matches=True,
    )
    assert t.dia.lt(t.dia_fin).all() and t.id_sesion.is_unique
    return t[["id_sesion", "nivel"]].sort_values("id_sesion").reset_index(drop=True)


pd.testing.assert_frame_equal(intervalos(), ultimo_inicio())
for f in (intervalos, ultimo_inicio):
    print(f.__name__, round(1000 * median(repeat(f, number=1, repeat=7)), 3), "ms")
print("Candidatas:", len(r.merge(h, on="id_socio")), "Finales:", len(intervalos()))
