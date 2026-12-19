from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_03"

c = pd.read_csv(datos / "cuentas.csv").set_index("id_cuenta", verify_integrity=True)
m = pd.read_csv(datos / "contratos.csv")
fechas = ["2026-06-30", "2026-07-31", "2026-08-31", "2026-09-30"]
assert set(m.cierre) == set(fechas) and m.id_cuenta.isin(c.index).all()
f = m.pivot(index="id_cuenta", columns="cierre", values="mrr").reindex(index=c.index, columns=fechas)
f = f.fillna(0).astype(int)
f.columns = ["jun", "jul", "ago", "sep"]
vuelve = (f.sep > 0) & (f.ago == 0) & (f[["jun", "jul"]].max(axis=1) > 0)
out = c.join(f).loc[vuelve].groupby("origen").agg(regresos=("sep", "size"), mrr=("sep", "sum"))
print(out.to_csv(), end="")
