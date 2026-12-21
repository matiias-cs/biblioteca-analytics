"""RA-130 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cartera

x = cartera()
r = (
    x.assign(
        pendientes=x.saldo.gt(0),
        abonadas=x.abonos.gt(0),
        parciales=x.saldo.gt(0) & x.abonos.gt(0),
    )
    .groupby("clase_da")[["pendientes", "abonadas", "parciales"]]
    .sum()
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
