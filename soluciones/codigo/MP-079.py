from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_18"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


viajes = leer("viajes_ro")
recibos = leer("recibos_ro")

bases = leer("bases_ro")
dias = leer("cal_ro")
detalle = recibos.merge(viajes[["viaje", "destino_ro"]], validate="m:1", on="viaje")
salidas = viajes.groupby(["origen_ro", "sale"]).enviadas.sum()
entradas = detalle.groupby(["destino_ro", "llega"]).recibidas.sum()
brechas = {}
for fila in bases.sort_values("base_id").itertuples():
    i = fila.base_id
    saldo = fila.inicial
    brechas[i] = []
    for d in sorted(dias.dia):
        saldo += entradas.get((i, d), 0) - salidas.get((i, d), 0)
        brechas[i].append(max(0, fila.minimo - saldo))


def asignar(tope):
    extra = dict.fromkeys(brechas, 0)
    for _ in range(tope):
        mejoras = {i: sum(v > extra[i] for v in lista) for i, lista in brechas.items()}
        mejor = min(mejoras, key=lambda i: (-mejoras[i], i))
        if mejoras[mejor] == 0:
            break
        extra[mejor] += 1
    filas = []
    for i, lista in brechas.items():
        antes = sum(lista)
        despues = sum(max(0, v - extra[i]) for v in lista)
        filas.append([i, extra[i], antes, despues, antes - despues])
    return pd.DataFrame(
        filas, columns=["base_id", "extra", "antes", "despues", "ahorro"]
    )


assert asignar(135).despues.sum() == 0 and asignar(50).despues.sum() == 412
print(asignar(100).to_csv(index=False), end="")
