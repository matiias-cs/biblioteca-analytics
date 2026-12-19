from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_11"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


g = leer("giros").merge(leer("destinos"), on="id_destino", validate="many_to_one")
g["tope"] = g.dia_salida + g.plazo
r = leer("retornos")
r["devueltas"] = r.aptas + r.rotas


def foto(dia, envios, retornos):
    x = envios[envios.dia_salida <= dia].copy()
    reg = retornos[retornos.dia_regreso <= dia].groupby("id_giro").devueltas.sum()
    pendientes = x.enviadas - x.id_giro.map(reg).fillna(0).astype(int)
    assert pendientes.ge(0).all()
    return [
        dia,
        pendientes.sum(),
        pendientes[x.tope <= dia].sum(),
        (pendientes * x.garantia).sum(),
    ]


assert foto(7, g, r) == foto(7, g[g.dia_salida <= 7], r[r.dia_regreso <= 7])
print("dia,pendientes,vencidas,retenido")
for d in range(7, 29, 7):
    print(*foto(d, g, r), sep=",")
