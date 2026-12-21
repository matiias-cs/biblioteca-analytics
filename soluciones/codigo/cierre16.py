"""Cierre reproducible de práctica. No actualiza ni borra cierres anteriores."""

import argparse
import csv
import json
import sqlite3
import sys
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from tempfile import TemporaryDirectory

from repara16 import CASOS, VENTA, extraer, leer, transformar


def exportar(ruta, filas):
    with ruta.open("x", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)


def cargar(db, eventos, datos, rechazos):
    # La clave primaria impide introducir dos versiones vigentes de la misma orden.
    with db:
        db.execute(
            "CREATE TABLE capturas (evento INTEGER PRIMARY KEY, contenido TEXT NOT NULL)"
        )
        db.execute(
            "CREATE TABLE partes (orden INTEGER PRIMARY KEY,"
            + ", ".join(k + " INTEGER NOT NULL" for k in VENTA[1:])
            + ", CHECK(minutos BETWEEN 1 AND 600), CHECK(en_plazo IN (0,1)))"
        )
        db.execute(
            "CREATE TABLE excluidas (orden INTEGER PRIMARY KEY, evento INTEGER REFERENCES capturas, motivo TEXT, fallos INTEGER)"
        )
        db.executemany(
            "INSERT INTO capturas VALUES (?,?)",
            [(e["evento"], json.dumps(e, sort_keys=True)) for e in eventos],
        )
        db.executemany(
            "INSERT INTO partes VALUES (" + ",".join("?" for _ in VENTA) + ")",
            [[x[c] for c in VENTA] for x in datos],
        )
        db.executemany(
            "INSERT INTO excluidas VALUES (?,?,?,?)",
            [(x["orden"], x["evento"], x["motivo"], x["fallos"]) for x in rechazos],
        )
        if db.execute(
            "SELECT COUNT(*) FROM partes JOIN excluidas USING(orden)"
        ).fetchone()[0]:
            raise ValueError("Una orden está en las dos salidas")
        if {f["orden"] for f in eventos} != {x["orden"] for x in datos + rechazos}:
            raise ValueError("Hay órdenes sin resolver")


def publicar(salida, caso):
    intentos = []
    try:
        registros = extraer(caso, intentos)
        datos, rechazos = transformar(registros)
        referencia = sorted(
            [{k: int(v) for k, v in f.items()} for f in leer("partes")],
            key=lambda x: x["orden"],
        )
        if referencia != datos:
            raise ValueError("No coincide con el parte independiente")
        salida.mkdir(exist_ok=True, parents=True)
        sello = datetime.now(UTC).strftime("%Y%m%dT%H%M%S%fZ")
        destino = salida / ("cierre_" + sello)
        with TemporaryDirectory(dir=salida, prefix=".temporal_") as temp:
            t = Path(temp)
            trabajo = t / "publicable"
            trabajo.mkdir()
            with closing(sqlite3.connect(trabajo / "repara.sqlite")) as db:
                db.execute("PRAGMA foreign_keys=ON")
                cargar(db, registros, datos, rechazos)
                db.row_factory = sqlite3.Row
                semanas = [
                    dict(i)
                    for i in db.execute("""SELECT semana, COUNT(*) AS filas, SUM(bruto_cent) AS bruto_cent,
                    SUM(coste_cent) AS coste_cent, SUM(bruto_cent-coste_cent) AS margen,
                    SUM(en_plazo) AS en_plazo FROM partes GROUP BY semana ORDER BY semana""")
                ]
            exportar(trabajo / "partes_rp.csv", datos)
            exportar(trabajo / "excluidas.csv", rechazos)
            exportar(trabajo / "semanal.csv", semanas)
            control = {
                "ejecucion_utc": sello,
                "escenario": caso,
                "peticiones": intentos,
                "eventos": len(registros),
                "validas": len(datos),
                "excluidas": len(rechazos),
            }
            (trabajo / "control.json").write_text(
                json.dumps(control, indent=2), encoding="utf-8"
            )
            if destino.exists():
                raise FileExistsError(destino)
            trabajo.rename(destino)
        return destino
    except Exception:
        print("Historial (página, intento, estado)", intentos, file=sys.stderr)
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--salida", required=True, type=Path)
    parser.add_argument("--escenario", choices=CASOS, default="normal")
    args = parser.parse_args()
    try:
        print("Cierre publicado en", publicar(args.salida, args.escenario))
    except (OSError, ValueError, KeyError, sqlite3.Error) as error:
        sys.exit(f"Cierre detenido. {error}")
