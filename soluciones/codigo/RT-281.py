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
intentos["falsa"] = intentos.ok & ~intentos.valida
intentos["error"] = ~intentos.ok
excepciones = intentos.loc[intentos.falsa]
print(
    excepciones[
        claves + ["intento", "leidas", "filas", "suma_cent", "total_cent"]
    ].to_string(index=False)
)
print("Conservan las filas:", excepciones.leidas.eq(excepciones.filas).sum())
resumen = intentos.groupby("fuente", as_index=False).agg(
    intentos=("dia", "size"),
    ok=("ok", "sum"),
    valida=("valida", "sum"),
    falsa=("falsa", "sum"),
    error=("error", "sum"),
)
assert (resumen.valida + resumen.falsa + resumen.error).equals(resumen.intentos)
imprimir(resumen)
