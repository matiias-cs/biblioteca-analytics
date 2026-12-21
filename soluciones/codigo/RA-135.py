"""RA-135 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
r = x[x.mes == 8].groupby("canal_co")[["margen", "consultas", "plazas"]].sum()
r["doble_soporte"] = r.margen - 6 * r.consultas

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
