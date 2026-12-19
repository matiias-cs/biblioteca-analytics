from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_03"

r = pd.read_csv(datos / "recepciones.csv")
assert r.id_recepcion.is_unique


def integrar(actual, lote):
    juntos = pd.concat([actual, lote], ignore_index=True).drop_duplicates()
    if juntos.id_recepcion.duplicated().any():
        raise ValueError("Conflicto en id_recepcion. Conservar la versión anterior.")
    return juntos.sort_values("id_recepcion").reset_index(drop=True)


def informar(f):
    return f.groupby(f.fecha_recibida.str[:7]).agg(
        filas=("id_recepcion", "size"), recibidas=("recibidas", "sum"),
        rechazadas=("rechazadas", "sum")).assign(aceptadas=lambda d: d.recibidas-d.rechazadas)


meses = [r[r.fecha_recibida.str[:7] == "2026-" + mes] for mes in ("08", "09", "10")]
actual = r.iloc[:0].copy()
for lote in meses:
    actual = integrar(actual, lote)
    pd.testing.assert_frame_equal(actual, integrar(actual, lote))
pd.testing.assert_frame_equal(actual, r.sort_values("id_recepcion").reset_index(drop=True))
conflicto = meses[1].iloc[[0]].copy()
conflicto["recibidas"] += 1
try:
    integrar(actual, conflicto)
except ValueError as exc:
    print(exc)
else:
    raise AssertionError("Faltó detectar un conflicto")
print(informar(actual))
