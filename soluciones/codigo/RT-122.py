from pathlib import Path
from statistics import median
from time import perf_counter

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_06"

p = pd.read_csv(datos / "pulseras.csv")
m = pd.read_csv(datos / "movimientos.csv")
assert p.id_pulsera.is_unique and m.id_mov.is_unique
assert m.id_pulsera.isin(p.id_pulsera).all()
assert set(m.tipo) == {"Recarga","Compra","Reembolso","Envia","Recibe"}
m["cambio"] = m.soles.where(~m.tipo.isin(["Envia","Compra"]), -m.soles)
m["venta"] = (-m.cambio).where(m.tipo.isin(["Compra","Reembolso"]), 0)


def preparar(factor):
    partes = [m.assign(id_pulsera=m.id_pulsera+480*k, id_mov=m.id_mov+len(m)*k)
              for k in range(factor)]
    datos_mov = pd.concat(partes, ignore_index=True)
    return datos_mov.sort_values(["id_pulsera","minuto","id_mov"]).reset_index(drop=True)


def bucle(x):
    estado, out = {}, []
    for i, c in x[["id_pulsera","cambio"]].itertuples(index=False, name=None):
        estado[i] = estado.get(i,0) + c
        out.append(estado[i])
    return pd.Series(out, index=x.index, name="cambio", dtype="int64")


def vector(x):
    return x.groupby("id_pulsera", sort=False).cambio.cumsum()


for factor in [1,20]:
    x = preparar(factor)
    pd.testing.assert_series_equal(bucle(x),vector(x))
    tiempos = {bucle:[], vector:[]}
    for ronda in range(6):
        for fn in ([bucle,vector] if ronda%2==0 else [vector,bucle]):
            inicio = perf_counter()
            y = fn(x)
            tiempos[fn].append((perf_counter()-inicio)*1000)
    for fn,ms in tiempos.items():
        print(len(x),fn.__name__,[round(v,4) for v in ms],"mediana ms",round(median(ms),4))
