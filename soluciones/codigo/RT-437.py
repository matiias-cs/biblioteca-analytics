"""RT-437 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import clasificar, leer

x = clasificar(leer("remesas_da"), leer("facturas_da"))
x["lote"] = (x.fila_da - 1) // 150 + 1
r = x.groupby("lote").agg(
    filas=("fila_da", "size"), primera=("fila_da", "min"), ultima=("fila_da", "max")
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
