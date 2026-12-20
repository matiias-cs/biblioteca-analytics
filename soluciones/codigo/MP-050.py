import argparse
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_13"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


r = leer("recorridos").set_index("id_ruta", verify_integrity=True)
b = leer("bultos")
tasas = leer("peajes").groupby("id_ruta").peaje_cent.sum()
r["costo"] = r.fijo_cent + tasas.reindex(r.index, fill_value=0)
r["ingreso"] = b.groupby("id_ruta").flete_cent.sum().reindex(r.index, fill_value=0)
r["margen"] = r.ingreso - r.costo
planes = {}
for pct in range(0, 21, 5):
    t = r.copy()
    t["nuevo"] = t.margen + (t.ingreso * pct + 50) // 100
    t["rescates"] = (t.margen < 0) & (t.nuevo >= 0)
    t["deficit"] = (-t.nuevo).clip(lower=0)
    planes[pct] = t.groupby("tramo")[["margen", "rescates", "deficit", "nuevo"]].sum()
salida = pd.concat(planes, names=["porcentaje", "tramo"])
print(salida)


def elegir(meta):
    return next((pct for pct, t in planes.items() if t.rescates.sum() >= meta), None)


assert elegir(31) is None
tasa = elegir(25)
print("Porcentaje elegido:", tasa)
if tasa is not None:
    imprimir(planes[tasa].reset_index())

# La exportación es opcional. Exige una carpeta nueva para proteger tu trabajo.
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--salida", type=Path, help="Carpeta nueva para exportar los CSV"
    )
    carpeta = parser.parse_args().salida
    if carpeta is not None:
        carpeta.mkdir(parents=True, exist_ok=False)

        salida.reset_index().to_csv(carpeta / "Tramos.csv", index=False)
        salida.groupby(level="porcentaje").sum().to_csv(carpeta / "Tarifas.csv")
