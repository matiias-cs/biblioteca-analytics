from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_04"

c = pd.read_csv(datos / "compras.csv")
assert c.id_compra.is_unique
assert set(c.estado) <= {"Valida", "Devuelta"}
v = c[c.estado == "Valida"].copy()
v["tramo"] = v.hora_compra // 168 + 1
out = v.groupby("tramo").agg(compras=("id_compra", "size"), ventas=("importe", "sum"))
assert out.ventas.sum() + c.loc[c.estado == "Devuelta", "importe"].sum() == c.importe.sum()
assert [(x // 168 + 1) for x in [167, 168, 719]] == [1, 2, 5]
print(out.to_csv(), end="")
