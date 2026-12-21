import pandas as pd
from repara16 import ENTEROS, extraer, leer

filas = extraer()
origen = sorted(leer("capturas"), key=lambda x: int(x["evento"]))
for f in origen:
    for c in ENTEROS:
        f[c] = int(f[c])
assert filas == origen
df = pd.DataFrame(filas)
# El contrato fija 30 filas por página en el recorrido normal.
df["pagina"] = (df.evento - 1) // 30 + 1
df["correccion"] = df.rev.eq(2)
resumen = df.groupby("pagina", as_index=False).agg(
    filas=("evento", "size"),
    ordenes=("orden", "nunique"),
    correccion=("correccion", "sum"),
)
print(resumen.to_csv(index=False), end="")
