"""Laboratorio de Ronda. Cierre de lotes semanales en SQLite en memoria."""

import argparse
import csv
import json
import sqlite3
import sys
from pathlib import Path

src = Path(__file__).resolve().parents[2] / "datos" / "csv_18"


def filas(nombre):
    with (src / (nombre + "_ro.csv")).open(encoding="utf-8") as f:
        it = csv.reader(f)
        next(it)
        return sorted(tuple(map(int, row)) for row in it)


def nuevo():
    db = sqlite3.connect(":memory:")
    db.executescript("""
 PRAGMA foreign_keys=ON;
 CREATE TABLE viajes(id INTEGER PRIMARY KEY,sale INT,origen INT,destino INT,unidades INT CHECK(unidades>0),flete INT);
 CREATE TABLE recibos(id INTEGER PRIMARY KEY,viaje INTEGER REFERENCES viajes(id),llega INT,unidades INT CHECK(unidades>0));
 CREATE TABLE lotes(fin INTEGER PRIMARY KEY,contenido TEXT NOT NULL);
 """)
    return db


def particion(fin):
    return (
        [t for t in filas("viajes") if fin - 7 < t[1] <= fin],
        [t for t in filas("recibos") if fin - 7 < t[2] <= fin],
    )


def estado(db):
    v, env = db.execute(
        "SELECT COUNT(*),COALESCE(SUM(unidades),0) FROM viajes"
    ).fetchone()
    r, rec = db.execute(
        "SELECT COUNT(*),COALESCE(SUM(unidades),0) FROM recibos"
    ).fetchone()
    fin = db.execute("SELECT COALESCE(MAX(fin),0) FROM lotes").fetchone()[0]
    return fin, v, r, env, rec, env - rec


def publicar(db, fin, alterar=False, fallar=False):
    v, r = particion(fin)
    if alterar:
        r[0] = (*r[0][:3], r[0][3] + 1)
    carga = json.dumps([v, r])
    with db:
        anterior = db.execute(
            "SELECT contenido FROM lotes WHERE fin=?", (fin,)
        ).fetchone()
        if anterior:
            if anterior[0] != carga:
                raise ValueError(
                    "Cambió el lote ya confirmado. Prepara una versión corregida."
                )
            return "repetido"
        if fin != estado(db)[0] + 7 or fin not in (7, 14, 21):
            raise ValueError("Falta la semana anterior.")
        db.executemany("INSERT INTO viajes VALUES (?,?,?,?,?,?)", v)
        db.executemany("INSERT INTO recibos VALUES (?,?,?,?)", r)
        # La suma de las partes nunca puede superar la carga ni anticipar la salida.
        error = db.execute("""SELECT v.id FROM viajes v JOIN recibos r ON v.id=r.viaje
            GROUP BY v.id,v.unidades,v.sale HAVING SUM(r.unidades)>v.unidades OR MIN(r.llega)<v.sale""").fetchone()
        if error:
            raise ValueError("Recepción inválida en viaje " + str(error[0]))
        db.execute("INSERT INTO lotes VALUES (?,?)", (fin, carga))
        if fallar:
            raise RuntimeError("Interrupción antes de confirmar.")
    return "publicado"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "pasos",
        nargs="*",
        default=["7", "14", "21"],
        help="Secuencia de 7, 14, 21, fallo14 o cambio14",
    )
    pasos = parser.parse_args().pasos
    db = nuevo()
    print("intento,estado,dia,viajes,recibos,enviadas,entregadas,pendientes")
    for paso in pasos:
        if paso not in ["7", "14", "21", "fallo14", "cambio14"]:
            parser.error("Paso desconocido")
        try:
            resultado = publicar(
                db,
                14 if paso.endswith("14") else int(paso),
                alterar=paso == "cambio14",
                fallar=paso == "fallo14",
            )
        except (ValueError, RuntimeError, sqlite3.IntegrityError) as exc:
            print(exc, file=sys.stderr)
            resultado = "retenido"
        print(paso, resultado, *estado(db), sep=",")
    db.close()
