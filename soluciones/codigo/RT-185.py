import sys
from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_06"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


m = leer("movimientos")
p = leer("pulseras")

assert m.id_mov.is_unique
t = m.merge(p[["id_pulsera", "pase"]], on="id_pulsera", how="left", validate="many_to_one")
assert not t.pase.isna().any()
t["neto"] = t.soles * t.tipo.map(
    {"Compra": 1, "Reembolso": -1, "Recarga": 0, "Recibe": 0, "Envia": 0}
)
assert not t.neto.isna().any()
res = t.groupby("pase").agg(filas=("id_mov", "size"), neto=("neto", "sum"))
if len(sys.argv) > 1:
    sql = pd.read_csv(sys.argv[1], encoding="utf-8-sig", sep=None, engine="python")
    sql.columns = sql.columns.str.lower()
    pd.testing.assert_frame_equal(res, sql.set_index("pase").sort_index(), check_dtype=False)
print(res.to_csv(), end="")
