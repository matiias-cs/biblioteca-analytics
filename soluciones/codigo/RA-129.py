"""RA-129 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
t = x[(x.mes == 7) & (x.plazas > 0)].copy()
t["sin_uso"] = t.activas.eq(0).astype(int)
t["baja"] = t.cuenta.isin(x[(x.mes == 8) & (x.plazas == 0)].cuenta)
r = t.groupby("sin_uso").agg(cuentas=("cuenta", "size"), bajas=("baja", "sum"))

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
