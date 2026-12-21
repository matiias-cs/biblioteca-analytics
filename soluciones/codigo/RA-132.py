"""RA-132 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cartera

x = cartera()
r = (
    x.assign(caso=x.saldo.gt(0) & x.edad.gt(0))
    .groupby("zona_da")
    .agg(
        vencidas=("caso", "sum"),
        docs=("doc", "size"),
        vencido=("vencido", "sum"),
        importe=("importe", "sum"),
    )
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
