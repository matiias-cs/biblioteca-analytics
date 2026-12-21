from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_18"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


viajes = leer("viajes_ro")
recibos = leer("recibos_ro")


def control(datos):
    elegibles = viajes.loc[viajes.sale + 2 <= 21].copy()
    partes = datos.merge(elegibles, on="viaje", validate="m:1")
    a_tiempo = (
        partes.loc[partes.llega <= partes.sale + 2].groupby("viaje").recibidas.sum()
    )
    elegibles["tarde"] = elegibles.viaje.map(a_tiempo).fillna(0) < elegibles.enviadas
    return elegibles.groupby("origen_ro").agg(
        maduro=("viaje", "size"), tarde=("tarde", "sum")
    )


resultado = control(recibos)
assert resultado.equals(control(recibos[recibos.llega <= 21]))
print(resultado.to_csv(), end="")
