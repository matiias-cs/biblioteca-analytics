from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_18"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


viajes = leer("viajes_ro")
recibos = leer("recibos_ro")

partes = recibos.merge(viajes, validate="m:1", on="viaje")
assert (
    partes.groupby("viaje").recibidas.sum().eq(viajes.set_index("viaje").enviadas).all()
)
# La entrega posterior no puede prolongar la exposición más allá del corte.
noches = partes.llega.clip(upper=22) - partes.sale
assert noches.ge(0).all()
partes["unidad_dia"] = noches * partes.recibidas
partes["rapidas"] = partes.recibidas.where(noches.eq(0), 0)
resultado = partes.groupby("destino_ro")[["unidad_dia", "rapidas"]].sum()
# Segunda vía. Solo se emplean eventos hasta el día 21.
dias = range(1, 22)
salidas = viajes.groupby("sale").enviadas.sum().reindex(dias, fill_value=0)
entradas = recibos.groupby("llega").recibidas.sum().reindex(dias, fill_value=0)
assert (salidas - entradas).cumsum().sum() == resultado.unidad_dia.sum()
print(resultado.to_csv(), end="")
