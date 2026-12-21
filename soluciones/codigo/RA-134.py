"""RA-134 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
t = x[x.mes == 8].copy()
r = (
    t.assign(altas=t.nueva > 0, reactivadas=t.retorno > 0)
    .groupby("canal_co")[["altas", "reactivadas", "nueva", "retorno"]]
    .sum()
)

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
