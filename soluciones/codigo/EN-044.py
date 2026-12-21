"""EN-044 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
t = x[(x.mes == 8) & (x.antes > 0)]
r = (
    t.assign(bajas=t.baja.gt(0))
    .groupby("canal_co")
    .agg(
        iniciales=("cuenta", "size"),
        bajas=("bajas", "sum"),
        mrr_perdido=("baja", "sum"),
    )
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
