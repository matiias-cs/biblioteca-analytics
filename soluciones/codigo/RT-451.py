"""RT-451 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
x = x.sort_values(["local_ba", "plato", "dia"])
g = x.groupby(["local_ba", "plato"]).demanda
x["semanal"] = (g.shift(7) - x.demanda).abs()
x["promedio"] = (
    g.transform(lambda z: z.shift().rolling(7).mean()).round() - x.demanda
).abs()
r = x[x.dia >= 22].groupby("plato")[["semanal", "promedio"]].sum()

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
