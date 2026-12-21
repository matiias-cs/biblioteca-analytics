"""RT-456 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import jornadas

x = jornadas()
x["semana"] = (x.dia - 1) // 7 + 1
r = x.assign(fuera=x.exceso.gt(0)).groupby("semana")[["fuera", "exceso"]].sum()
r["pico"] = x.groupby("semana").exceso.max()

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
