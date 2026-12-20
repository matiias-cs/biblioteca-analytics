import argparse
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_14"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


f = leer("funciones_bu").merge(leer("salas_bu"), on="id_sala", validate="many_to_one")
caja = leer("mov_bu").groupby("id_funcion")[["entradas", "importe_cent"]].sum()
f = f.join(caja, on="id_funcion", validate="one_to_one")
for c in ["entradas", "importe_cent"]:
    f[c] = f[c].fillna(0).astype(int)
f["margen"] = f.importe_cent - f.fijo_cent
f["semana"] = (f.dia - 1) // 7 + 1
f["ahorro"] = f.fijo_cent * 6 // 10 - f.importe_cent
elegibles = (
    f[f.ahorro > 0]
    .sort_values(["semana", "ahorro", "id_funcion"], ascending=[True, False, True])
    .copy()
)
elegibles["orden"] = elegibles.groupby("semana").cumcount() + 1
print("Una retirada por semana:", elegibles.loc[elegibles.orden == 1, "ahorro"].sum())
elegidas = elegibles[elegibles.orden <= 2]
print(elegidas[["semana", "id_funcion", "ahorro"]].to_string(index=False))
resumen = elegidas.groupby("semana", as_index=False).agg(
    funciones=("id_funcion", "size"),
    entradas=("entradas", "sum"),
    ahorro=("ahorro", "sum"),
)
imprimir(resumen)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--salida", type=Path, help="Carpeta nueva para los CSV de análisis"
    )
    carpeta = parser.parse_args().salida
    if carpeta is not None:
        carpeta.mkdir(parents=True, exist_ok=False)
        elegibles.to_csv(carpeta / "Candidatas.csv", index=False)
