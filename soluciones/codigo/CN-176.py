"""CN-176 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cartera

x = cartera()
y = x[(x.vence.between(91, 110)) & (x.saldo > 0)].copy()
y["libre"] = y.saldo.where(y.disputa == 0, 0)
r = y.groupby("zona_da")[["saldo", "libre"]].sum()
r["escenario"] = r.libre * 7 // 10

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
