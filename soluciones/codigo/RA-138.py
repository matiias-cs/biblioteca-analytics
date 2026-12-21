"""RA-138 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
r = (
    x.assign(reembolso=x.devueltas * x.tarifa)
    .groupby("plato")[["servidas", "devueltas", "reembolso"]]
    .sum()
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
