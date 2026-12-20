"""Seguimiento local de las particiones de Butaca. No escribe datos ni se conecta a servicios."""

import argparse
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATOS = BASE.parents[1] / "datos" / "csv_14"


def leer(ruta):
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        return list(csv.DictReader(archivo))


def ingerir(caso):
    referencia = {int(m["id_mov"]): m for m in leer(DATOS / "mov_bu.csv")}
    orden = [1, 2, 3, 4, 5]
    if caso == "ausente":
        orden.remove(3)
    if caso in ("reenvio", "conflicto"):
        orden.append(5)
    almacen = {}
    repetidos = 0
    for i, semana in enumerate(orden):
        ruta = BASE / "entrada" / f"semana={semana:02d}" / "mov_bu.csv"
        registros = leer(ruta)
        if caso == "conflicto" and i == 5:
            registros[0]["importe_cent"] = str(int(registros[0]["importe_cent"]) + 100)
        for fila in registros:
            clave = int(fila["id_mov"])
            if 1 + (int(fila["dia_carga"]) - 1) // 7 != semana:
                raise ValueError(f"El movimiento {clave} aparece en otra partición")
            if clave in almacen:
                if almacen[clave] != fila:
                    raise ValueError(f"Conflicto de contenido en id_mov {clave}")
                repetidos += 1
            else:
                almacen[clave] = fila
    if almacen.keys() != referencia.keys():
        raise ValueError(
            f"Faltan {len(referencia.keys() - almacen.keys())} movimientos y sobran {len(almacen.keys() - referencia.keys())}"
        )
    if almacen != referencia:
        raise ValueError("Las filas difieren del registro de control")
    print(f"{len(almacen)} movimientos únicos · {repetidos} reenvíos idénticos")
    return almacen


def simular(movs, ventana, cambiar):
    salas = {t["id_sala"]: int(t["fijo_cent"]) for t in leer(DATOS / "salas_bu.csv")}
    funciones = leer(DATOS / "funciones_bu.csv")
    dias = {f["id_funcion"]: int(f["dia"]) for f in funciones}
    costo = sum(salas[f["id_sala"]] for f in funciones)
    if len(dias) != len(funciones) or any(
        m["id_funcion"] not in dias for m in movs.values()
    ):
        raise ValueError("Falta una función o la cartelera contiene claves repetidas")
    # Cada partición guarda los ID publicados de su día de negocio.
    publicadas = {}

    def reemplazar(primero, ultimo, corte):
        for dia in range(primero, ultimo + 1):
            publicadas[dia] = {
                k
                for k, m in movs.items()
                if dias[m["id_funcion"]] == dia and int(m["dia_carga"]) <= corte
            }

    def informar(etapa):
        ids = set().union(*publicadas.values())
        ingreso = sum(int(movs[k]["importe_cent"]) for k in ids)
        print(
            f"{etapa} · omitidos {len(movs) - len(ids)} · ingreso {ingreso} · margen {ingreso - costo}"
        )

    ultimo = max(int(m["dia_carga"]) for m in movs.values())
    for hoy in range(1, ultimo + 1):
        reemplazar(max(1, hoy - ventana + 1), hoy, hoy)
    informar("Inicial")
    if cambiar:
        reemplazar(27, 33, 33)
        informar("Cambio")
        for etapa in ["Reparado", "Repetido"]:
            reemplazar(1, 28, 33)
            informar(etapa)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--caso",
        choices=["normal", "reenvio", "ausente", "conflicto", "incidente"],
        default="normal",
    )
    parser.add_argument(
        "--ventana",
        type=int,
        choices=range(1, 8),
        default=7,
        help="La opción incidente usa siempre tres días al inicio",
    )
    args = parser.parse_args()
    try:
        movs = ingerir(args.caso)
        incidente = args.caso == "incidente"
        simular(movs, 3 if incidente else args.ventana, incidente)
    except (ValueError, KeyError, OSError) as error:
        print("RETENER ·", error)
        raise SystemExit(1) from None
