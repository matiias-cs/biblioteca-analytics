"""EN-046 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
r = x[x.dia > 21].groupby("plato")[["demanda", "faltan", "hechas"]].sum()

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
