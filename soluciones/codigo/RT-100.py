from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_05"

s = pd.read_csv(datos / "salidas.csv")
c = pd.read_csv(datos / "conteos.csv")
assert s.id_viaje.is_unique


c = c.sort_values(["id_viaje","parada"]).copy()
c["bordo"] = (c.suben-c.bajan).groupby(c.id_viaje).cumsum()
c["pk"] = c.bordo * c.km_tramo
m = c.groupby("id_viaje").agg(km=("km_tramo","sum"), pk=("pk","sum"),
                                pico=("bordo","max"), rechazos=("sin_plaza","sum"))
v = s.loc[s.estado.eq("Realizada")].merge(m, left_on="id_viaje", right_index=True,
                                         how="left", validate="one_to_one")
assert v.km.gt(0).all() and v.pico.le(v.plazas).all()
v["ak"] = v.plazas * v.km
alerta = 5*v.pk >= 4*v.ak
real = v.rechazos.gt(0)
v["aciertos"] = alerta & real
v["falsas"] = alerta & ~real
v["omisiones"] = ~alerta & real
v["descartes"] = ~alerta & ~real
out = v.groupby("ruta")[["aciertos","falsas","omisiones","descartes"]].sum()
assert out.sum().sum() == len(v)
print(out.to_csv(),end="")
