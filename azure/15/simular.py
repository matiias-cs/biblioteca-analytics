"""Ensayo en memoria de la recepción de Racimo. Nunca modifica la entrada."""

import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

SECUENCIAS = {
    "normal": [1, 2, 3, 4],
    "reenvio": [1, 2, 2, 3, 4],
    "ausente": [1, 2, 4],
    "conflicto": [1, 2, 2],
}


def simular(escenario, entrada):
    confirmados = {}
    ids = set()
    log = []
    for intento, lote in enumerate(SECUENCIAS[escenario], 1):
        ruta = entrada / f"lote={lote:02}" / "envios.jsonl"
        contenido = ruta.read_bytes()
        if escenario == "conflicto" and intento == 3:
            # Cambio de una lectura solo en memoria.
            lineas = contenido.splitlines()
            primera = json.loads(lineas[0])
            primera["bandejas"][0]["lectura"] = "0.001"
            lineas[0] = json.dumps(primera, separators=(",", ":")).encode()
            contenido = b"\n".join(lineas) + b"\n"
        huella = hashlib.sha256(contenido).hexdigest()
        registros = [json.loads(linea) for linea in contenido.splitlines()]
        claves = {r["id_envio"] for r in registros}
        if (
            len(registros) != 84
            or len(claves) != 84
            or any(
                r["lote"] != lote
                or (r["dia"] - 1) // 7 + 1 != lote
                or not isinstance(r["bandejas"], list)
                for r in registros
            )
        ):
            raise ValueError(f"Cabeceras o lote incorrectos en {ruta}")
        estado = "alta"
        if lote in confirmados:
            estado = "reenvio" if confirmados[lote] == huella else "conflicto"
        elif ids & claves:
            estado = "conflicto"
        nuevas = vacios = bandejas = 0
        if estado == "alta":
            nuevas = len(claves)
            vacios = sum(not r["bandejas"] for r in registros)
            bandejas = sum(len(r["bandejas"]) for r in registros)
            confirmados[lote] = huella
            ids.update(claves)
        log.append(
            {
                "intento": intento,
                "lote": lote,
                "estado": estado,
                "nuevas": nuevas,
                "acumuladas": len(ids),
                "vacios": vacios,
                "bandejas": bandejas,
                "huella": huella,
            }
        )
        if estado == "conflicto":
            break
    faltantes = sorted(set(range(1, 5)) - confirmados.keys())
    return log, faltantes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("escenario", nargs="?", choices=SECUENCIAS, default="normal")
    parser.add_argument(
        "--entrada", type=Path, default=Path(__file__).resolve().parent / "entrada"
    )
    args = parser.parse_args()
    bitacora, faltan = simular(args.escenario, args.entrada)
    salida = csv.DictWriter(
        sys.stdout, fieldnames=list(bitacora[0]), lineterminator="\n"
    )
    salida.writeheader()
    salida.writerows(bitacora)
    print(
        "Lotes pendientes:",
        faltan,
        "· Corte continuo:",
        min(faltan) - 1 if faltan else 4,
        file=sys.stderr,
    )
    if any(f["estado"] == "conflicto" for f in bitacora):
        print(
            "Detener la publicación. Conservar la versión confirmada.", file=sys.stderr
        )
        sys.exit(2)
