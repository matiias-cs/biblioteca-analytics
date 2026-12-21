"""RT-452 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
t = x[(x.dia == 28) & (x.local_ba == 1)].copy()
t["unitario"] = t.tarifa - t.coste
t = t.sort_values(["unitario", "plato"], ascending=[False, True])
t["plan"] = (
    (65 - t.demanda.cumsum() + t.demanda)
    .clip(lower=0)
    .where(lambda z: z < t.demanda, t.demanda)
)
t["margen"] = t.plan * t.unitario
r = t[["plato", "demanda", "unitario", "plan", "margen"]]

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
