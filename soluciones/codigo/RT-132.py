from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_06"

p = pd.read_csv(datos / "pulseras.csv")
m = pd.read_csv(datos / "movimientos.csv")
assert p.id_pulsera.is_unique and m.id_mov.is_unique
assert m.id_pulsera.isin(p.id_pulsera).all()
assert set(m.tipo) == {"Recarga","Compra","Reembolso","Envia","Recibe"}
m["cambio"] = m.soles.where(~m.tipo.isin(["Envia","Compra"]), -m.soles)
m["venta"] = (-m.cambio).where(m.tipo.isin(["Compra","Reembolso"]), 0)

def integrar(base, lote):
    previo = pd.concat([base,lote],ignore_index=True).drop_duplicates()
    if previo.id_mov.duplicated().any():
        raise ValueError("Conflicto de identificador")
    return previo


def cierre(f):
    return p.set_index("id_pulsera").inicial.add(f.groupby("id_pulsera").cambio.sum(),fill_value=0).astype(int)


viejo = m[m.lote <= 5]
ultimo = m[m.lote == 6]
actual = integrar(viejo,ultimo)
pd.testing.assert_frame_equal(actual,integrar(actual,ultimo))
pd.testing.assert_series_equal(cierre(m),cierre(actual))
assert cierre(actual).ge(0).all()
try:
    integrar(actual,ultimo.iloc[:1].assign(soles=999))
except ValueError:
    pass
else:
    raise AssertionError("No se detectó el conflicto")
out = ultimo.merge(p, on="id_pulsera",validate="many_to_one").groupby("pase").agg(
    movimientos=("id_mov","size"),pulseras=("id_pulsera","nunique"),cambio=("cambio","sum"))
print(out.to_csv(),end="")
