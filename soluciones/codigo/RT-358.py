import sqlite3
from contextlib import closing

from cierre16 import cargar
from repara16 import extraer, transformar

filas = extraer()
datos, rechazos = transformar(filas)
print("intento,eventos,partes,excluidas")
with closing(sqlite3.connect(":memory:")) as db:
    db.execute("PRAGMA foreign_keys=ON")
    # La misma estructura que en el cierre. Se prepara sin filas para aislar la prueba.
    cargar(db, [], [], [])
    for intento in (1, 2):
        try:
            with db:
                db.executemany(
                    "INSERT INTO capturas VALUES (?,?)",
                    [(x["evento"], str(x)) for x in filas],
                )
                db.executemany(
                    "INSERT INTO partes VALUES (?,?,?,?,?,?,?,?,?,?)",
                    [tuple(x.values()) for x in datos],
                )
                if intento == 1:
                    raise RuntimeError("Interrupción deliberada")
                db.executemany(
                    "INSERT INTO excluidas VALUES (?,?,?,?)",
                    [tuple(x.values()) for x in rechazos],
                )
        except RuntimeError:
            if intento != 1:
                raise
        conteos = [
            db.execute("SELECT COUNT(*) FROM " + tabla).fetchone()[0]
            for tabla in ("capturas", "partes", "excluidas")
        ]
        print(intento, *conteos, sep=",")
    assert not db.execute(
        "SELECT orden FROM partes INTERSECT SELECT orden FROM excluidas"
    ).fetchall()
