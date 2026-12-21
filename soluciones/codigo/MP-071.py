"""Control de versiones en una base de práctica temporal. Sin servicios externos."""

import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "azure" / "17"))
from simular import calcular


def guardar(db, dia, version, caso="original"):
    filas = calcular(dia, caso)
    estado = json.dumps(filas, sort_keys=True)
    with db:
        previa = db.execute(
            "SELECT estado FROM manifiestos WHERE dia=? AND version=?", (dia, version)
        ).fetchone()
        if previa:
            if previa[0] != estado:
                raise ValueError("Versión ya ocupada")
            return
        db.execute("INSERT INTO manifiestos VALUES (?,?,?)", (dia, version, estado))
        db.executemany(
            "INSERT INTO salida VALUES (?,?,?,?)",
            [(dia, version, r["nodo"], 1 - r["afectado"]) for r in filas],
        )
        db.execute(
            "INSERT INTO activa VALUES (?,?) ON CONFLICT(dia) DO UPDATE SET version=excluded.version WHERE excluded.version>activa.version",
            (dia, version),
        )


def resumen(db):
    return db.execute(
        "SELECT dia,MAX(CASE WHEN nodo=9 THEN ok END),MAX(CASE WHEN nodo=10 THEN ok END),MAX(CASE WHEN nodo=11 THEN ok END),MAX(CASE WHEN nodo=12 THEN ok END) FROM salida JOIN activa USING(dia,version) GROUP BY dia ORDER BY dia"
    ).fetchall()


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.executescript("""
 CREATE TABLE manifiestos(dia int,version int,estado text,PRIMARY KEY(dia,version));
 CREATE TABLE salida(dia int,version int,nodo int,ok int,PRIMARY KEY(dia,version,nodo));
 CREATE TABLE activa(dia int primary key,version int);
 """)
    for d in range(1, 15):
        guardar(db, d, 1)
    base = resumen(db)
    guardar(db, 14, 1)
    for fallo in ["ciclo", "duplicado", "incompleto"]:
        try:
            guardar(db, 14, 2, fallo)
        except ValueError:
            pass
        else:
            raise AssertionError(fallo)
        assert resumen(db) == base
    assert db.execute("SELECT COUNT(*) FROM salida").fetchone()[0] == 168
    guardar(db, 14, 2, "costos")
    assert resumen(db)[-1] == (14, 1, 1, 0, 0)
    guardar(db, 14, 3, "recuperado")
    assert resumen(db)[-1] == (14, 1, 1, 1, 1)
    print("dia,ok9,ok10,ok11,ok12")
    for row in base:
        print(*row, sep=",")
    db.close()
