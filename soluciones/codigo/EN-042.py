"""EN-042 · Comprobación reproducible. Ejecuta desde la biblioteca completa."""

from soporte19 import cartera, leer

x = cartera()
p = leer("pagos_da")
r = (
    x.merge(p[p.dia <= 90][["doc", "abono"]], how="left", on="doc")
    .groupby("zona_da")
    .importe.sum()
    .to_frame("erroneo")
)
r["correcto"] = x.groupby("zona_da").importe.sum()
r["exceso"] = r.erroneo - r.correcto

if __name__ == "__main__":
    tabla = r.reset_index() if r.index.name is not None else r.copy()
    tabla = tabla.sort_values(tabla.columns[0]).astype(int)
    print(tabla.to_csv(index=False), end="")
