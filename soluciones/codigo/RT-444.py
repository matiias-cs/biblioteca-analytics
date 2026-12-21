"""RT-444 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
x["acumulado"] = x.groupby("cuenta").margen.cumsum()
x["cumple"] = x.acumulado >= x.cac
a = (
    x[(x.alta <= 5) & (x.edad <= 3)]
    .groupby(["canal_co", "cuenta"])
    .cumple.max()
    .reset_index()
)
r = a.groupby("canal_co").agg(cuentas=("cuenta", "size"), recuperan=("cumple", "sum"))
r["pendientes"] = r.cuentas - r.recuperan

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
