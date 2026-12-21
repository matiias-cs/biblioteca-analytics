"""CN-180 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
t = x[(x.mes == 8) & (x.consultas >= 3)]
r = t.groupby("canal_co").agg(
    cuentas=("cuenta", "size"), consultas=("consultas", "sum")
)
r["ahorro"] = 6 * r.cuentas
r["neto"] = r.ahorro - 90

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
