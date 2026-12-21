"""MP-090 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
x = x.sort_values(["local_ba", "plato", "dia"])
x["plan"] = x.groupby(["local_ba", "plato"]).demanda.shift(7)
y = x[x.dia > 21].copy()
y["exceso"] = (y.plan - y.demanda).clip(lower=0)
y["deficit"] = (y.demanda - y.plan).clip(lower=0)
y["coste_plan"] = y.exceso * (y.coste - y.rescate) + y.deficit * (y.tarifa - y.coste)
y["coste_real"] = y.sobran * (y.coste - y.rescate) + y.faltan * (y.tarifa - y.coste)
r = y.groupby("local_ba")[["coste_real", "coste_plan"]].sum()
r["ahorro"] = r.coste_real - r.coste_plan

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
