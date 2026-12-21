"""RA-133 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
y = x[x.mes == 8]
r = y.groupby("canal_co").agg(total=("cuenta", "size"), mrr=("mrr", "sum"))
r["pagan"] = y[y.plazas > 0].groupby("canal_co").size()

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
