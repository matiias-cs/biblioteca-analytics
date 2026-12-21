"""CN-179 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
t = x[(x.mes == 8) & (x.plazas > 0)]
r = (
    t.assign(vacias=t.plazas - t.activas)
    .groupby("canal_co")[["vacias", "plazas", "mrr"]]
    .sum()
)
r["perdida"] = r.vacias * 5

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
