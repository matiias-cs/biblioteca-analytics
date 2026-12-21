from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_18"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


viajes = leer("viajes_ro")
recibos = leer("recibos_ro")


def calcular(corte, comprobantes):
    v = viajes.loc[viajes.sale <= corte].copy()
    r = comprobantes.loc[comprobantes.llega <= corte]
    assert r.recibo.is_unique and v.viaje.is_unique and r.viaje.isin(v.viaje).all()
    v["entregadas"] = (
        v.viaje.map(r.groupby("viaje").recibidas.sum()).fillna(0).astype(int)
    )
    v["pendientes"] = v.enviadas - v.entregadas
    assert v.pendientes.ge(0).all()
    v["completos"] = v.pendientes.eq(0)
    v["parciales"] = v.pendientes.gt(0) & v.entregadas.gt(0)
    v["sin_recibo"] = v.entregadas.eq(0)
    return v.groupby("destino_ro")[
        ["enviadas", "entregadas", "pendientes", "completos", "parciales", "sin_recibo"]
    ].sum()


resultado = calcular(14, recibos)
copia = recibos.copy()
copia.loc[copia.llega > 14, "recibidas"] += 100
pd.testing.assert_frame_equal(resultado, calcular(14, copia))
print(resultado.to_csv(), end="")
