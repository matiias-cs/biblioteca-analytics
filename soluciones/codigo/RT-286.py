from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_13"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


contrato = leer("contrato_mu")
claves = ["dia", "fuente"]
intentos = leer("intentos_mu").merge(
    contrato, on=claves, validate="many_to_one", how="left", indicator=True
)
assert intentos["_merge"].eq("both").all()
intentos["ok"] = intentos.estado.eq("OK")
intentos["valida"] = (
    intentos.ok
    & intentos.leidas.eq(intentos.filas)
    & intentos.suma_cent.eq(intentos.total_cent)
)
validos = (
    intentos.loc[intentos.valida]
    .sort_values(["fin_min", "intento"])
    .drop_duplicates(claves)
)
base = contrato[claves].merge(
    validos[claves + ["inicio_min", "fin_min"]],
    on=claves,
    how="left",
    validate="one_to_one",
)


def escenario(fuente):
    fin = base.fin_min.copy()
    filas = base.fuente.eq(fuente) & fin.notna()
    fin.loc[filas] = (fin.loc[filas] - 10).clip(lower=base.loc[filas, "inicio_min"])
    tiempos = fin.groupby(base.dia).agg(["count", "max"])
    completos = tiempos.loc[tiempos["count"].eq(3), "max"]
    return int(completos.le(60).sum()), int((completos - 60).clip(lower=0).sum())


_, inicial = escenario(None)
filas = []
for nombre in sorted(base.fuente.unique()):
    puntuales, retraso = escenario(nombre)
    filas.append((nombre, puntuales, retraso, inicial - retraso))
imprimir(pd.DataFrame(filas, columns=["fuente", "puntuales", "retraso", "ahorro"]))
