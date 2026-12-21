"""Ensayo local de la publicación diaria de Ámbar. Solo lee los CSV."""

import argparse
import csv
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "datos" / "csv_17"


def leer(nombre):
    with (BASE / (nombre + "_am.csv")).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def calcular(dia, caso="original"):
    activos = leer("activos")
    ids = {int(r["nodo"]) for r in activos}
    if len(ids) != len(activos) or ids != set(range(1, 13)):
        raise ValueError("Revisa las claves del catálogo.")
    arcos = [(int(r["padre_am"]), int(r["hijo_am"])) for r in leer("arcos")]
    pruebas = [
        (int(r["nodo"]), int(r["falla"]))
        for r in leer("pruebas")
        if int(r["dia"]) == dia
    ]
    if caso == "ciclo":
        arcos.append((12, 1))
    if caso == "duplicado":
        pruebas += pruebas[:1]
    if caso in ["costos", "incompleto", "recuperado"]:
        pruebas = [(i, 0 if caso != "costos" or i == 2 else f) for i, f in pruebas]
    if caso == "incompleto":
        pruebas = [(i, f) for i, f in pruebas if i != 12]
    if (
        len(pruebas) != len(ids)
        or {i for i, _ in pruebas} != ids
        or any(f not in [0, 1] for i, f in pruebas)
    ):
        raise ValueError(
            "Controles ausentes, repetidos o no válidos. Conserva la versión previa."
        )
    if len(arcos) != len(set(arcos)) or any(
        a not in ids or b not in ids for a, b in arcos
    ):
        raise ValueError("Relaciones duplicadas o nodos desconocidos.")
    dep = {i: set() for i in ids}
    for a, b in arcos:
        dep[b].add(a)
    flags = dict(pruebas)
    tiempo = {int(x["nodo"]): int(x["demora"]) for x in activos}
    out = {}
    for i in TopologicalSorter(dep).static_order():
        queda = bool(flags[i]) or any(out[p]["afectado"] for p in dep[i])
        inicio = max([out[p]["fin_sano"] for p in dep[i]], default=0)
        out[i] = {
            "nodo": i,
            "falla": flags[i],
            "afectado": int(queda),
            "fin_sano": inicio + tiempo[i],
            "trabajo": int(queda) * tiempo[i],
        }
    return [out[i] for i in sorted(out)]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dia", type=int, choices=range(1, 15), default=14)
    p.add_argument(
        "--caso",
        choices=[
            "original",
            "ciclo",
            "duplicado",
            "costos",
            "incompleto",
            "recuperado",
        ],
        default="original",
    )
    args = p.parse_args()
    try:
        rows = calcular(args.dia, args.caso)
    except (CycleError, ValueError) as e:
        sys.exit("Publicación detenida. " + str(e))
    w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
