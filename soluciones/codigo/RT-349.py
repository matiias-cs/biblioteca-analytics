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
completo = contraste(tasas(x))
# Filtrar pares enteros conserva el grupo comparable de cada piloto restante.
r = pd.concat(
    [
        panel(x.loc[x.par_id != k].assign(omite=k), "omite")
        for k in sorted(x.par_id.unique())
    ],
    ignore_index=True,
)
print("Contraste completo", completo)
print(
    r[["omite", "pp"]].assign(distancia=(r.pp - completo).abs()).to_string(index=False)
)
imprimir(r.drop(columns="pp"))
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--grafico", action="store_true", help="Mostrar el gráfico con Matplotlib"
    )
    if parser.parse_args().grafico:
        import matplotlib.pyplot as plt

        ax = r.plot.scatter(x="pp", y="omite", color="#096556", s=65, figsize=(8, 5))
        ax.axvline(completo, linestyle="--", color="#a74b19", label="Todos los pares")
        ax.set(
            title="Cambio al excluir cada par",
            xlabel="Diferencia de cambios (pp)",
            ylabel="Par excluido",
            yticks=range(1, 9),
        )
        ax.legend()
        plt.tight_layout()
        plt.show()
