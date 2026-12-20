import argparse
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_15"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"), dtype={"lectura": "string"})


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


x = leer("jornadas_pi").merge(leer("clubes_pi"), on="id_club", validate="many_to_one")
x["semana"] = (x.dia - 1) // 7 + 1


def preparar(t, corte):
    t = t.copy()
    t["celda"] = t.grupo + t.dia.gt(corte).map({False: "Antes", True: "Despues"})
    return t


def tasas(t):
    totales = t.groupby("celda")[["reservas", "ausencias"]].sum()
    return 100 * totales.ausencias / totales.reservas


def contraste(v):
    return (v["PilotoDespues"] - v["PilotoAntes"]) - (
        v["ComparacionDespues"] - v["ComparacionAntes"]
    )


def panel(t, clave):
    filas = []
    for k, datos_grupo in t.groupby(clave):
        z = datos_grupo.groupby("celda")[["reservas", "ausencias"]].sum()
        fila = {clave: k}
        for n, c in enumerate(
            ["PilotoAntes", "PilotoDespues", "ComparacionAntes", "ComparacionDespues"],
            1,
        ):
            fila[f"r{n}"] = z.loc[c, "reservas"]
            fila[f"a{n}"] = z.loc[c, "ausencias"]
        fila["pp"] = contraste(tasas(datos_grupo))
        filas.append(fila)
    return pd.DataFrame(filas)


x = preparar(x, 42)
m = leer("avisos_pi").merge(leer("clubes_pi"), on="id_club", validate="many_to_one")
assert m.grupo.eq("Piloto").all() and m.dia.gt(42).all()
controles = panel(x, "par_id")
escenario = controles.merge(
    m.groupby("par_id", as_index=False).agg(
        margen_cent=("margen_cent", "first"), intentos=("enviados", "sum")
    ),
    validate="one_to_one",
)
escenario["adicionales"] = -escenario.pp * escenario.r2 / 100
escenario["bruto"] = escenario.adicionales * escenario.margen_cent / 100
escenario["coste"] = escenario.intentos * 15 / 100
escenario["neto"] = escenario.bruto - escenario.coste
promo = x.loc[x.promo == 1, "par_id"].unique()
print("Neto con todos los pares (S/)", escenario.neto.sum().round(2))
print(
    "Neto sin par promocionado (S/)",
    escenario.loc[~escenario.par_id.isin(promo), "neto"].sum().round(2),
)
print("Fracción de equilibrio", escenario.coste.sum() / escenario.bruto.sum())
imprimir(controles.drop(columns="pp"))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--salida", type=Path, help="Carpeta nueva para los CSV de análisis"
    )
    carpeta = parser.parse_args().salida
    if carpeta is not None:
        carpeta.mkdir(parents=True, exist_ok=False)
        escenario.to_csv(carpeta / "escenario_por_par.csv", index=False)
