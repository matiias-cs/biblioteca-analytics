from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_04"

c = pd.read_csv(datos / "cupos.csv", parse_dates=["fecha"])
e = pd.read_csv(datos / "estancias.csv", parse_dates=["llegada", "salida"])
e = e[e.estado == "Alojada"].copy()
assert e.id_estancia.is_unique and (e.llegada < e.salida).all()
inicio = pd.Timestamp("2026-11-01")
limite = pd.Timestamp("2026-12-01")
e = e.loc[(e.llegada < limite) & (e.salida > inicio)].copy()
e["llegada"] = e.llegada.clip(lower=inicio)
e["salida"] = e.salida.clip(upper=limite)
altas = e.groupby(["sede", "llegada"]).size().rename_axis(["sede", "fecha"])
bajas = e.groupby(["sede", "salida"]).size().rename_axis(["sede", "fecha"])
c = c.sort_values(["sede", "fecha"]).set_index(["sede", "fecha"], verify_integrity=True)
assert (c.groupby(level=0).size() == 30).all()
assert c.index.get_level_values("fecha").isin(pd.date_range(inicio, periods=30)).all()
c["saldo"] = altas.reindex(c.index, fill_value=0) - bajas.reindex(c.index, fill_value=0)
c["noches"] = c.groupby(level=0).saldo.cumsum()
c["libres"] = c.habitaciones - c.bloqueadas - c.noches
assert (c[["noches", "libres"]] >= 0).all().all()
assert c.noches.sum() == (e.salida-e.llegada).dt.days.sum()
total = c.groupby(level=0)[["noches", "libres"]].sum()
print(total.to_csv(), end="")
