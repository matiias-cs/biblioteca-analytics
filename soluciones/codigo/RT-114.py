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

def verificar(m):
    sal = m.loc[m.tipo.eq("Envia")].copy()
    ent = m.loc[m.tipo.eq("Recibe")].copy()
    pares = sal.merge(ent, left_on="id_mov", right_on="referencia", suffixes=("_s","_e"),
                      how="outer", indicator=True, validate="one_to_one")
    assert pares._merge.eq("both").all()
    assert pares.id_pulsera_s.ne(pares.id_pulsera_e).all()
    assert pares.soles_s.eq(pares.soles_e).all() and pares.minuto_s.eq(pares.minuto_e).all()
    return pares


v = verificar(m)
prueba = m.copy()
prueba.loc[prueba.tipo.eq("Recibe").idxmax(), "soles"] += 1
try:
    verificar(prueba)
except AssertionError:
    pass
else:
    raise AssertionError("Se aceptó un monto alterado")
v = v.merge(p, left_on="id_pulsera_s", right_on="id_pulsera", validate="many_to_one")
v["separados"] = v.lote_s.ne(v.lote_e)
out = v.groupby("pase").agg(envios=("id_mov_s","size"), importe=("soles_s","sum"), separados=("separados","sum"))
print(out.to_csv(),end="")
