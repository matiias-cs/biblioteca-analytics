"""CN-175 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import clientes

x = clientes()
y = x.sort_values(["exigible", "socio"], ascending=[False, True])
r = y.head(8)[["socio", "zona_da", "saldo", "exigible"]].copy()

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
