import argparse
import csv
from pathlib import Path

from repara16 import CAMPOS, extraer

parser = argparse.ArgumentParser()
parser.add_argument("--salida", type=Path, help="Carpeta nueva para los cuatro lotes")
carpeta = parser.parse_args().salida
filas = extraer()
if carpeta:
    carpeta.mkdir(exist_ok=False, parents=True)
print("lote,filas,versiones,ordenes")
for k in range(1, 5):
    registros = [x for x in filas if x["lote"] == k]
    pares = {(x["orden"], x["rev"]) for x in registros}
    print(k, len(registros), len(pares), len({x["orden"] for x in registros}), sep=",")
    if carpeta:
        with (carpeta / f"lote_{k}.csv").open("x", newline="", encoding="utf8") as f:
            w = csv.DictWriter(f, fieldnames=CAMPOS)
            w.writeheader()
            w.writerows(registros)
