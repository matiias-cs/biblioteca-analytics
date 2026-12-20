from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_14"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


m = leer("mov_bu").merge(
    leer("funciones_bu")[["id_funcion", "dia"]],
    on="id_funcion",
    validate="many_to_one",
    how="left",
)
assert m.id_mov.is_unique and m.dia.notna().all()
retraso = m.dia_carga - m.dia
assert retraso.min() >= 0
filas = []
for ancho in range(1, 8):
    # En la fecha de llegada, solo se releen las funciones de las últimas 'ancho' fechas.
    fuera = retraso >= ancho
    visible = m.loc[~fuera, "importe_cent"].sum()
    ajuste = m.loc[fuera, "importe_cent"].sum()
    assert visible + ajuste == m.importe_cent.sum()
    filas.append([ancho, fuera.sum(), ajuste, visible])
resumen = pd.DataFrame(filas, columns=["ventana", "omitidas", "ajuste", "visible"])
print("Mínimo sin pérdidas:", resumen.loc[resumen.omitidas.eq(0), "ventana"].min())
imprimir(resumen)
