"""EN-043 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
r = (
    x.assign(cac_unico=x.cac.where(x.edad == 0, 0))
    .groupby("canal_co")[["cac", "cac_unico"]]
    .sum()
)
r["exceso"] = r.cac - r.cac_unico

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
