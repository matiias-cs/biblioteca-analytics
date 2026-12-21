"""CN-177 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import clientes

x = clientes()
y = x[x.exceso > 0].copy()
y["minimo"] = y[["exceso", "exigible"]].min(axis=1)
y["resta"] = y.exceso - y.minimo
r = y.groupby("clase_da")[["exceso", "minimo", "resta"]].sum()

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
