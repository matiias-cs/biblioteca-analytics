from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_03"

o = pd.read_csv(datos / "ordenes.csv", parse_dates=["fecha_promesa"])
r = pd.read_csv(datos / "recepciones.csv", parse_dates=["fecha_recibida"])
e = o.loc[(o.estado == "Vigente") & (o.fecha_promesa <= "2026-09-30")].copy()
assert e.id_orden.is_unique and r.id_recepcion.is_unique
lotes = r.merge(e[["id_orden", "fecha_promesa"]], validate="many_to_one", on="id_orden")
lotes["aceptadas"] = lotes.recibidas - lotes.rechazadas
a_tiempo = lotes.loc[lotes.fecha_recibida <= lotes.fecha_promesa]
e["a_tiempo"] = e.id_orden.map(a_tiempo.groupby("id_orden").aceptadas.sum()).fillna(0).astype(int)
e["cumple"] = (e.a_tiempo >= e.unidades).astype(int)
salida = e.groupby("proveedor").agg(ordenes=("id_orden", "size"), cumplen=("cumple", "sum"))
print(salida.to_csv(), end="")
assert len(e) == salida.ordenes.sum()
