"""MP-087 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
t = x[x.alta <= 4].copy()
t = t[t.edad <= 4]
t["sigue"] = t.plazas.gt(0).groupby(t.cuenta).cummin()
r = (
    t.assign(pagan=t.plazas.gt(0))
    .groupby("edad")
    .agg(
        poblacion=("cuenta", "size"),
        pagan=("pagan", "sum"),
        continuas=("sigue", "sum"),
        mrr=("mrr", "sum"),
    )
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
