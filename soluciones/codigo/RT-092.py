from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_05"

s = pd.read_csv(datos / "salidas.csv")
c = pd.read_csv(datos / "conteos.csv")
assert s.id_viaje.is_unique


def auditar(s, c):
    ids = s.loc[s.estado == "Realizada", "id_viaje"]
    esperado = pd.MultiIndex.from_product([ids, range(1,8)], names=["id_viaje","parada"])
    recibido = pd.MultiIndex.from_frame(c[["id_viaje","parada"]])
    return len(esperado.difference(recibido)), len(recibido.difference(esperado)), int(recibido.duplicated().sum())


assert auditar(s,c) == (0,0,0)
prueba = pd.concat([c.iloc[1:], c.iloc[[1]]], ignore_index=True)
assert len(prueba) == len(c) and auditar(s,prueba) == (1,0,1)
totales = c.groupby("id_viaje").suben.sum()
s["realizadas"] = s.estado.eq("Realizada").astype(int)
s["canceladas"] = s.estado.eq("Cancelada").astype(int)
s["vacias"] = s.id_viaje.map(totales).eq(0).astype(int)
out = s.groupby("ruta").agg(programadas=("id_viaje","size"), realizadas=("realizadas","sum"),
                            canceladas=("canceladas","sum"), vacias=("vacias","sum"))
print(out.to_csv(), end="")
