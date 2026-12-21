"""Reporte local para una semana. No reemplaza los reportes ya existentes."""

import argparse
import csv
from pathlib import Path


def reporte(semana, salida):
    if semana not in (1, 2, 3, 4):
        raise ValueError("Semana inválida")
    archivo = Path(__file__).resolve().parents[2] / "datos" / "csv_16" / "partes_rp.csv"
    tabla = {k: [k, 0, 0, 0, 0, 0] for k in range(1, 8)}
    vistos = set()
    with archivo.open(encoding="utf-8", newline="") as f:
        for x in csv.DictReader(f):
            clave = int(x["orden"])
            if clave in vistos:
                raise ValueError(f"Orden repetida {clave}")
            vistos.add(clave)
            if int(x["semana"]) != semana:
                continue
            t = tabla[int(x["id_sucursal"])]
            t[1] += 1
            t[2] += int(x["en_plazo"])
            t[3] += int(x["bruto_cent"])
            t[4] += int(x["coste_cent"])
            t[5] = t[3] - t[4]
    salida.mkdir(exist_ok=True, parents=True)
    destino = salida / f"reporte_s{semana}.csv"
    with destino.open("x", encoding="utf8", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            ["id_sucursal", "filas", "en_plazo", "bruto_cent", "coste_cent", "margen"]
        )
        w.writerows(tabla.values())
    print(
        f"Semana {semana} · {sum(t[1] for t in tabla.values())} órdenes · margen en céntimos {sum(t[5] for t in tabla.values())}"
    )
    print(destino)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--semana", type=int, required=True, choices=range(1, 5))
    parser.add_argument("--salida", type=Path, required=True)
    args = parser.parse_args()
    try:
        reporte(args.semana, args.salida)
    except (ValueError, OSError) as e:
        parser.exit(1, str(e) + "\n")
