"""EN-045 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import jornadas

x = jornadas()
r = x.groupby("local_ba")[["fijo"]].sum()
r["mal"] = r.fijo * 4
r["exceso"] = r.mal - r.fijo

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
