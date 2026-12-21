"""CN-182 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import jornadas

x = jornadas()
y = x[x.dia.mod(7).isin([0, 6])]
r = y.groupby("local_ba")[["aporte", "fijo", "resultado"]].sum()
r["evitable"] = r.fijo * 3 // 4
r["cambio"] = r.evitable - r.aporte

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
