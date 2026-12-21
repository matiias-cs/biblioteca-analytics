"""Ensayo local de ingestión. Python 3.10+, SQLite en memoria, sin suscripción."""

import csv
import sqlite3
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "datos" / "csv_19"


def originales():
    with (DATA / "remesas_da.csv").open(encoding="utf-8") as f:
        return sorted(
            tuple(int(n) for n in fila.values()) for fila in csv.DictReader(f)
        )


def conexion():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE filas (id INTEGER PRIMARY KEY, abono INT, rev INT, doc INT,
                            dia INT, monto INT, vigente INT);
        CREATE TABLE aprobados (lote INTEGER PRIMARY KEY, filas INT NOT NULL);
    """)
    return db


def prueba(db, origen, intento):
    n = int(intento.removeprefix("fallo").removeprefix("cambio"))
    if not 1 <= n <= 5:
        raise ValueError("Elige un lote de 1 a 5.")
    ini = (n - 1) * 150 + 1
    fin = min(n * 150, 729)
    datos = [x for x in origen if ini <= x[0] <= fin]
    if [x[0] for x in datos] != list(range(ini, fin + 1)):
        return "rechazado"
    if intento.startswith("cambio"):
        fila = list(datos[0])
        fila[5] += 1
        datos[0] = tuple(fila)
    ultimo = db.execute("SELECT COALESCE(MAX(lote),0) FROM aprobados").fetchone()[0]
    if n <= ultimo:
        ya = db.execute(
            "SELECT * FROM filas WHERE id BETWEEN ? AND ? ORDER BY id", (ini, fin)
        ).fetchall()
        return "repetido" if ya == datos else "revisar"
    if n != ultimo + 1:
        return "en espera"
    try:
        with db:
            db.executemany("INSERT INTO filas VALUES(?,?,?,?,?,?,?)", datos)
            if intento.startswith("fallo"):
                raise InterruptedError("Interrupción de prueba")
            db.execute("INSERT INTO aprobados VALUES(?,?)", (n, len(datos)))
    except InterruptedError:
        return "revertido"
    return "confirmado"


if __name__ == "__main__":
    db = conexion()
    origen = originales()
    print("intento,estado,ultimo,filas")
    for intento in sys.argv[1:] or ["1", "2", "fallo3", "3", "3", "4", "5"]:
        estado = prueba(db, origen, intento)
        ultimo = db.execute("SELECT COALESCE(MAX(lote),0) FROM aprobados").fetchone()[0]
        total = db.execute("SELECT COUNT(*) FROM filas").fetchone()[0]
        print(intento, estado, ultimo, total, sep=",")
    db.close()
