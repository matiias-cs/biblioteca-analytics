import argparse
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_13"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


padron = leer("unidades")
pruebas = leer("inspecciones")
assert pruebas.id_unidad.isin(padron.id_unidad).all()
t = padron.merge(pruebas, on="id_unidad", how="left", validate="one_to_one")
factor = t.riesgo.map({"Alto": 2, "Bajo": 10})
assert factor.notna().all()
t["estimadas"] = (t.falla.fillna(0) * factor).astype(int)
t = t.merge(leer("talleres"), on="id_taller", validate="many_to_one")
t["gasto"] = t.falla.isna().astype(int) * t.prueba_sol
t["pendientes"] = t.estimadas - t.falla.fillna(0).astype(int)
t["neto"] = t.pendientes * t.perdida_sol - t.gasto
t["bloque"] = t.ciudad + "-" + t.riesgo
bloques = t.groupby("bloque")[["gasto", "pendientes", "neto"]].sum()
opciones = []
for mascara in range(1 << len(bloques)):
    elegidos = [nombre for j, nombre in enumerate(bloques.index) if mascara & (1 << j)]
    totales = bloques.loc[elegidos].sum()
    opciones.append(
        (int(totales.neto), int(totales.gasto), elegidos, int(totales.pendientes))
    )
filas = []
detalle = []
for limite in [10000, 15000, 20000]:
    viables = [x for x in opciones if x[1] <= limite]
    neto, gasto, lista, pendientes = min(viables, key=lambda x: (-x[0], x[1], x[2]))
    filas.append([limite, gasto, pendientes, neto])
    detalle.extend((limite, nombre) for nombre in lista)
seleccion = pd.DataFrame(detalle, columns=["presupuesto", "bloque"])
print(seleccion.to_string(index=False))
planes = pd.DataFrame(filas, columns=["presupuesto", "gasto", "pendientes", "neto"])
imprimir(planes)

# La exportación es opcional. Exige una carpeta nueva para proteger tu trabajo.
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--salida", type=Path, help="Carpeta nueva para exportar los CSV"
    )
    carpeta = parser.parse_args().salida
    if carpeta is not None:
        carpeta.mkdir(parents=True, exist_ok=False)

        planes.to_csv(carpeta / "Planes.csv", index=False)
        seleccion.to_csv(carpeta / "Seleccion.csv", index=False)
        bloques.to_csv(carpeta / "Bloques.csv")
