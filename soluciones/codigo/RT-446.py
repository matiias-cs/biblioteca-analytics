"""RT-446 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import mensual

x = mensual()
t = x[(x.mes == 8) & (x.plazas >= 3) & (x.activas == 0)].sort_values(
    ["mrr", "cuenta"], ascending=[False, True]
)
r = t.head(7)[["cuenta", "canal_co", "plazas", "consultas", "mrr"]]

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
