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
cohorte = c.join(f).loc[f.jun > 0].copy()
cohorte["activas"] = (cohorte.sep > 0).astype(int)
cohorte["continuas"] = f.loc[cohorte.index].gt(0).all(axis=1).astype(int)
cohorte["retornan"] = cohorte.activas - cohorte.continuas
res = cohorte.groupby("origen").agg(cuentas=("jun", "size"), activas=("activas", "sum"),
    continuas=("continuas", "sum"), retornan=("retornan", "sum"), inicio=("jun", "sum"), fin=("sep", "sum"))
assert (res.activas == res.continuas + res.retornan).all()
assert res.inicio.sum() == m.loc[m.cierre == fechas[0], "mrr"].sum()
print(res.to_csv(), end="")
