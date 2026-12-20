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


pre = preparar(x[x.dia <= 42], 21)
serie = pre.groupby(["semana", "grupo"])[["ausencias", "reservas"]].sum()
print((100 * serie.ausencias / serie.reservas).unstack().round(2))
r = panel(pre, "par_id")
print(r[["par_id", "pp"]].to_string(index=False))
print("Placebo global", contraste(tasas(pre)))
imprimir(r.drop(columns="pp"))
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--grafico", action="store_true", help="Mostrar el gráfico con Matplotlib"
    )
    if parser.parse_args().grafico:
        import matplotlib.pyplot as plt

        tabla = (100 * serie.ausencias / serie.reservas).unstack()
        ax = tabla.rename(columns={"Comparacion": "Comparación"}).plot(
            marker="o", color=["#a74b19", "#096556"], figsize=(8, 4)
        )
        ax.axvline(3.5, label="Corte ficticio", color="#4c5a61", linestyle="--")
        ax.set(
            title="Seis semanas antes del piloto",
            xlabel="Semana",
            ylabel="Ausencias (%)",
        )
        ax.legend()
        plt.tight_layout()
        plt.show()
