"""Recuperación del histórico bruto y control de versiones por lote."""

import sys
from pathlib import Path

import pandas as pd
from soporte19 import clasificar, leer

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "azure" / "19"))
from simular import conexion, originales, prueba

db = conexion()
anterior = {}
resumen = []
datos = originales()
for paso in ["1", "2", "fallo3", "3", "3", "4", "5"]:
    estado = prueba(db, datos, paso)
    if estado != "confirmado":
        assert estado in ("repetido", "revertido")
        assert (
            db.execute("SELECT COUNT(*) FROM filas").fetchone()[0] == len(resumen) * 150
        )
        continue
    crudo = pd.read_sql_query(
        """SELECT id AS fila_da, abono, rev AS revision_da, doc, dia, monto, vigente FROM filas""",
        db,
    )
    # Recalcular solo las claves afectadas usando todo su historial disponible.
    afectadas = set(crudo[crudo.fila_da > (int(paso) - 1) * 150].abono)
    parcial = clasificar(crudo[crudo.abono.isin(afectadas)], leer("facturas_da"))
    actual = {k: v for k, v in anterior.items() if k not in afectadas}
    actual.update(parcial[parcial.motivo == 0].set_index("abono").monto.to_dict())
    ajustes = sum(actual[k] != anterior[k] for k in actual.keys() & anterior.keys())
    bajas = len(anterior.keys() - actual.keys())
    resumen.append([paso, len(actual), sum(actual.values()), ajustes, bajas])
    anterior = actual
assert anterior == leer("pagos_da").set_index("abono").monto.to_dict()
db.close()
print("lote,vigentes,importe,ajustes,bajas")
for fila in resumen:
    print(*fila, sep=",")
