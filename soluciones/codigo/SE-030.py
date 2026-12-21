"""SE-030 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cocina

x = cocina()
y = x[x.dia > 21].copy()
y["salvables"] = y.sobran.clip(upper=3).where(y.oferta == 0, 0)
y["ahorro"] = y.salvables * (y.coste - y.rescate)
r = y.groupby("plato")[["salvables", "ahorro", "faltan"]].sum()
r["neto"] = r.ahorro - 90

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
