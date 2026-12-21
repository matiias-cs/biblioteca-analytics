"""EN-041 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import clasificar, leer

x = clasificar(leer("remesas_da"), leer("facturas_da"))
r = (
    x[x.motivo.isin([1, 2, 3])]
    .groupby("motivo")
    .agg(filas=("fila_da", "size"), importe=("monto", "sum"))
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
