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
claves = ["id_tienda","fecha"]
def corregir(base, cambios):
    if cambios.duplicated(claves).any():
        raise ValueError("Más de una corrección por clave")
    nuevo = base.set_index(claves).copy()
    lot = cambios.set_index(claves)
    if not lot.index.isin(nuevo.index).all():
        raise ValueError("Clave ajena al cierre")
    if lot.isna().any().any() or lot.columns.tolist() != ["finales"]:
        raise ValueError("Se esperaba un nuevo total de ventas finales")
    nuevo.loc[lot.index,"finales"] = lot.finales
    nuevo["merma"] = nuevo.producidas-nuevo.tempranas-nuevo.finales
    if (nuevo.merma.lt(0) | nuevo.finales.lt(0)).any():
        raise ValueError("Cantidad imposible")
    nuevo["ingreso"] = nuevo.tempranas*5 + nuevo.finales*(5-2*nuevo.rebaja)
    nuevo["aporte"] = nuevo.ingreso-2*nuevo.producidas-nuevo.merma-nuevo.programa
    return nuevo.reset_index()[base.columns]


lote = pd.DataFrame({"id_tienda":[1,9],"fecha":pd.to_datetime(["2026-10-05","2026-10-23"]),"finales":[32,26]})
actual = corregir(d,lote)
pd.testing.assert_frame_equal(actual,corregir(actual,lote))
for malo in [pd.concat([lote,lote]),lote.assign(finales=999),lote.assign(id_tienda=999)]:
    try:
        corregir(actual,malo)
    except ValueError:
        continue
    raise AssertionError("El lote inválido fue aceptado")
def cierre(df):
    return df.loc[df.programa.gt(0)].groupby("zona")[["ingreso","merma","aporte"]].sum()
assert (cierre(actual).sum()-cierre(d).sum()).to_dict() == {"ingreso":-1, "merma":-1, "aporte":0}
print(cierre(actual).to_csv(),end="")
