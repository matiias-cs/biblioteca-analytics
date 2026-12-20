"""Reproduce un lote completo de Muelle sin modificar el disco ni conectarse a Azure."""

import argparse
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
FUENTES = {
    "Rutas": ("id_ruta", "fijo_cent"),
    "Bultos": ("id_bulto", "flete_cent"),
    "Peajes": ("id_peaje", "peaje_cent"),
}
CASOS = ("normal", "ausente", "corto", "importe", "huerfano", "duplicado")


def leer(ruta):
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def evaluar(dia, caso):
    if dia not in (6, 7, 8) or caso not in CASOS:
        raise ValueError("Elige un día y un caso del laboratorio.")
    contrato = leer(BASE.parents[1] / "datos" / "csv_13" / "contrato_mu.csv")
    esperado = {
        t["fuente"]: (int(t["filas"]), int(t["total_cent"]))
        for t in contrato
        if int(t["dia"]) == dia
    }
    if set(esperado) != set(FUENTES):
        raise ValueError("Faltan definiciones en el contrato.")
    entradas = {}
    errores = []
    for nombre in FUENTES:
        ruta = BASE / "entrada" / f"dia={dia:02d}" / f"{nombre}.csv"
        if not ruta.is_file() or (nombre == "Peajes" and caso == "ausente"):
            errores.append(f"{nombre} sin archivo")
        else:
            entradas[nombre] = leer(ruta)
    # Cada avería afecta únicamente a la copia en memoria.
    peajes = entradas.get("Peajes", [])
    if peajes:
        if caso == "corto":
            peajes.pop()
        elif caso == "importe":
            peajes[0]["peaje_cent"] = str(int(peajes[0]["peaje_cent"]) + 100)
        elif caso == "huerfano":
            peajes[0]["id_ruta"] = "-1"
        elif caso == "duplicado" and len(peajes) > 1:
            peajes[1]["id_peaje"] = peajes[0]["id_peaje"]
    rutas = {v["id_ruta"] for v in entradas.get("Rutas", [])}
    controles = {}
    for nombre, filas in entradas.items():
        clave, importe = FUENTES[nombre]
        observado = (len(filas), sum(int(t[importe]) for t in filas))
        controles[nombre] = observado
        if observado != esperado[nombre]:
            errores.append(
                f"{nombre} fuera de contrato. Se esperaba {esperado[nombre]}"
            )
        if len({t[clave] for t in filas}) != len(filas):
            errores.append(f"{nombre} con clave repetida")
        if nombre == "Rutas" and any(int(t["dia"]) != dia for t in filas):
            errores.append("Rutas de otra fecha")
        if nombre != "Rutas" and any(t["id_ruta"] not in rutas for t in filas):
            errores.append(f"{nombre} con ruta inexistente en el día")
    margen = None
    if not errores:
        margen = controles["Bultos"][1] - controles["Rutas"][1] - controles["Peajes"][1]
    return controles, errores, margen


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dia", choices=[6, 7, 8], type=int, default=8)
    parser.add_argument("--caso", choices=CASOS, default="normal")
    opciones = parser.parse_args()
    detalle, errores, margen = evaluar(opciones.dia, opciones.caso)
    for nombre, (filas, total) in detalle.items():
        print(f"{nombre} · {filas} filas · {total} céntimos")
    if errores:
        print("RETENER · " + " · ".join(errores))
        raise SystemExit(1)
    print(f"APTO para publicar · margen {margen} céntimos")
