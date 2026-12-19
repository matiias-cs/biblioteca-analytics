from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_05"

t = pd.read_csv(datos / "tiendas.csv")
h = pd.read_csv(datos / "hornadas.csv", parse_dates=["fecha"])
assert t.id_tienda.is_unique and not h.duplicated(["id_tienda", "fecha"]).any()
d = h.merge(t, on="id_tienda", how="left", validate="many_to_one")
assert d.grupo.notna().all()
d["merma"] = d.producidas-d.tempranas-d.finales
d["ingreso"] = 5*d.tempranas + (5-2*d.rebaja)*d.finales
d["programa"] = 8*((d.grupo=="Piloto") & (d.etapa=="Durante")).astype(int)
d["aporte"] = d.ingreso-2*d.producidas-d.merma-d.programa
assert d.merma.ge(0).all() and d.rebaja.isin([0,1]).all()
assert d.loc[d.programa.eq(0), "rebaja"].eq(0).all()
ensayo = d.loc[d.programa.gt(0)].copy()
ensayo["falla"] = 1-ensayo.rebaja
out = ensayo.groupby("zona").agg(dias=("fecha","size"), rebajas=("rebaja","sum"),
                                   fallas=("falla","sum"), programa=("programa","sum"))
assert (out.dias == out.rebajas + out.fallas).all()
assert (out.programa == 8*out.dias).all()
print(out.to_csv(), end="")
