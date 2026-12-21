"""Pruebas del laboratorio. Ejecutar dentro de la biblioteca extraída."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "azure" / "18"))
from simular import estado, nuevo, publicar

db = nuevo()
print("dia,viajes,recibos,enviadas,entregadas,pendientes")


def rechazar(fin, tipo, **opciones):
    antes = estado(db)
    try:
        publicar(db, fin, **opciones)
    except tipo:
        assert antes == estado(db)
    else:
        raise AssertionError("Se esperaba rechazar el lote")


publicar(db, 7)
print(*estado(db), sep=",")
rechazar(21, ValueError)
rechazar(14, RuntimeError, fallar=True)
publicar(db, 14)
anterior = estado(db)
assert publicar(db, 14) == "repetido"
assert estado(db) == anterior
rechazar(14, ValueError, alterar=True)
print(*estado(db), sep=",")
publicar(db, 21)
print(*estado(db), sep=",")
assert estado(db) == (21, 121, 141, 1553, 1457, 96)
db.close()
