from pathlib import Path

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


def corregir(hist):
    nuevo = hist.copy()
    nuevo.loc[(hist.id_socio == 1) & (hist.dia_inicio == 1), "dia_fin"] = 49
    nuevo.loc[(hist.id_socio == 1) & (hist.dia_fin == 61), "dia_inicio"] = 49
    return nuevo


cambio = corregir(h)
pd.testing.assert_frame_equal(corregir(cambio), cambio)
a = auditar(r, h).set_index("id_sesion")
b = auditar(r, cambio).set_index("id_sesion")
sel = r[(r.id_socio == 1) & (r.dia >= 49) & (r.dia < 52)]
reemplazo = auditar(sel, cambio).set_index("id_sesion")
# Los límites cambian también para sesiones sin cambio de precio.
parcial = a.copy()
limites = unir(r[r.id_socio == 1], cambio).set_index("id_sesion")[["dia_inicio", "dia_fin"]]
parcial.update(limites)
parcial = pd.concat([parcial.drop(reemplazo.index), reemplazo]).sort_index()
pd.testing.assert_frame_equal(parcial, b.sort_index())
print(reemplazo[["esperado", "dif"]].sort_index())
print("Total corregido:", b.esperado.sum(), "Errores:", b.dif.ne(0).sum())
