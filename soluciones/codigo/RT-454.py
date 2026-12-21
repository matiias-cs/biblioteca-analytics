"""RT-454 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
x["dds"] = (x.dia - 1) % 7
t = x.groupby(["plato", "local_ba", "dds", "oferta"]).demanda.mean().unstack().dropna()
t["dif"] = t[1] - t[0]
r = (
    t.groupby("plato")
    .dif.agg(["size", "mean"])
    .rename(columns={"size": "pares", "mean": "centesimas"})
)
r.centesimas = (r.centesimas * 100).round()

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
