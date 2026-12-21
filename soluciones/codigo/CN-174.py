"""CN-174 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
y = x[(x.oferta == 0) & (x.dia <= 21)].copy()
y["salvables"] = y.sobran.clip(upper=3)
y["ahorro"] = y.salvables * (y.coste - y.rescate)
r = y.groupby("plato")[["salvables", "ahorro"]].sum()
r["neto"] = r.ahorro - 270

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
