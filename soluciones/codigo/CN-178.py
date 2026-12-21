"""CN-178 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
t = x[(x.edad <= 2) & (x.alta <= 6)]
r = t.groupby("canal_co")[["margen"]].sum()
r["cac"] = t[t.edad == 0].groupby("canal_co").cac.sum()
r["neto"] = r.margen - r.cac
r["cuentas"] = t.groupby("canal_co").cuenta.nunique()

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
