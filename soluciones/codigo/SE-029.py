"""SE-029 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cartera

x = cartera()
r = (
    x[x.exigible > 0]
    .groupby("zona_da")
    .agg(docs=("doc", "size"), exigible=("exigible", "sum"))
)
r["grave"] = x[x.edad > 30].groupby("zona_da").exigible.sum()

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
