"""CN-181 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
y = x[x.dia >= 22].copy()
r = y.assign(bruto=y.sobran * y.rescate).groupby("local_ba")[["sobran", "bruto"]].sum()
r["neto"] = r.bruto - 7 * 40

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
