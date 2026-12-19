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
assert d.groupby(["pareja","grupo","etapa"]).size().eq(28).all()
def ajustes(d, campo):
    z = d.groupby(["pareja","grupo","etapa"])[campo].sum().unstack(["grupo","etapa"])
    assert z.shape == (12,4) and not z.isna().any().any()
    return (z["Piloto","Durante"]-z["Piloto","Antes"])-(z["Control","Durante"]-z["Control","Antes"])
efecto = ajustes(d,"aporte")
out = pd.DataFrame({"ajuste":efecto, "sin_pareja":efecto.sum()-efecto})
assert out.sin_pareja.sum() == 11*efecto.sum()
for k in efecto.index:
    assert efecto.drop(k).sum() == out.loc[k,"sin_pareja"]
print(out.to_csv(),end="")
