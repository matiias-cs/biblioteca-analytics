from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_12"


def leer(nombre):
    return pd.read_csv(datos / (nombre + ".csv"))


original = leer("registro_sol").query("lote==5").copy()
control = leer("catalogo_sol").query("lote==5").iloc[0]
alterada = original.copy()
alterada.loc[alterada.id_evento.eq(750), :] = original[
    original.id_evento.eq(743)
].to_numpy()


def revisar(tabla):
    esperados = set(range(control.desde_id, control.hasta_id + 1))
    ids = tabla.id_evento
    return (
        len(ids),
        tabla.kwh.sum(),
        ids.nunique(),
        len(esperados - set(ids)),
        ids.duplicated().sum(),
    )


resultado = pd.DataFrame(
    [[k, *revisar(df)] for k, df in [("Original", original), ("Sustituida", alterada)]],
    columns=["version", "filas", "suma_kwh", "distintos", "ausentes", "copias"],
)


def aceptar(fila):
    return (
        fila.filas == control.filas
        and fila.suma_kwh == control.suma_kwh
        and fila.ausentes == fila.copias == 0
    )


assert aceptar(resultado.iloc[0]) and not aceptar(resultado.iloc[1])

print(resultado.to_csv(index=False), end="")
