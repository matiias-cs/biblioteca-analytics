"""RT-433 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
y = (
    x[x.edad <= 2]
    .groupby(["alta", "cuenta"])
    .agg(meses=("mes", "size"), minimo=("plazas", "min"), final=("plazas", "last"))
    .reset_index()
)
z = y[y.meses == 3]
r = (
    z.assign(continua=z.minimo.gt(0), al_final=z.final.gt(0))
    .groupby("alta")
    .agg(
        elegibles=("cuenta", "size"),
        continua=("continua", "sum"),
        al_final=("al_final", "sum"),
    )
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
