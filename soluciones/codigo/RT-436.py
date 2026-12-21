"""RT-436 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
t = x.groupby(["dia", "plato"])[["faltan", "sobran"]].sum()
t["movibles"] = t.min(axis=1)
r = t.groupby("plato")[["faltan", "sobran", "movibles"]].sum()
r["restan"] = r.faltan - r.movibles

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
