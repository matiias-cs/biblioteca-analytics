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


x = preparar(x, 42)
v = tasas(x)
print(v, "\nDiD en pp", contraste(v))
imprimir(x.groupby("celda", as_index=False)[["reservas", "ausencias"]].sum())
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--grafico", action="store_true", help="Mostrar el gráfico con Matplotlib"
    )
    if parser.parse_args().grafico:
        import matplotlib.pyplot as plt

        serie = pd.DataFrame(
            {g: [v[g + "Antes"], v[g + "Despues"]] for g in ("Piloto", "Comparacion")},
            index=["Antes", "Después"],
        )
        ax = serie.rename(columns={"Comparacion": "Comparación"}).plot(
            marker="o", color=["#096556", "#a74b19"], figsize=(7, 4)
        )
        ax.set(
            ylabel="Ausencias (%)",
            title="Tasa de ausencia por grupo",
            xticks=[0, 1],
            xticklabels=["Antes", "Después"],
        )
        plt.tight_layout()
        plt.show()
