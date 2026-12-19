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


def control(t):
    return (
        t.assign(bloque=(t.dia - 1) // 10 + 1)
        .groupby("bloque")
        .agg(
            sesiones=("id_sesion", "size"),
            esperado=("esperado", "sum"),
            cobrado=("cobrado_cent", "sum"),
        )
    )


cortes = [auditar(r[r.dia.between(inicio, inicio + 9)], h) for inicio in range(1, 61, 10)]
todo = pd.concat(cortes, ignore_index=True)
repetido = pd.concat([todo, cortes[2]], ignore_index=True)
assert repetido.id_sesion.duplicated().sum() == len(cortes[2])


def consolidar(entrada):
    sin_repetir = entrada.drop_duplicates()
    if not sin_repetir.id_sesion.is_unique:
        raise ValueError("Conflicto para la misma sesion")
    return sin_repetir.sort_values("id_sesion").reset_index(drop=True)


pd.testing.assert_frame_equal(consolidar(repetido), consolidar(auditar(r, h)))
print("Carga inicial aceptada:", len(todo))
print("Reenvío sin altas:", len(repetido) - len(todo), "repetidas")
conflicto = cortes[2].iloc[[0]].copy()
conflicto["cobrado_cent"] += 1
try:
    consolidar(pd.concat([todo, conflicto]))
except ValueError as ex:
    print(ex)
else:
    raise AssertionError("Se acepto una sesion alterada")
print(control(consolidar(repetido)))
