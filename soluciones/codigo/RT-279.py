from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_12"


def leer(nombre):
    return pd.read_csv(datos / (nombre + ".csv"))


contactos = leer("contactos")
respuesta = (
    contactos.query("actor=='Agente'").groupby("id_caso").minuto.min().rename("primera")
)
casos = leer("consultas").join(respuesta, on="id_caso", validate="1:1")


def pico(c):
    aperturas = c.inicio.value_counts()
    respuestas = c.primera.dropna().astype(int).value_counts()
    curva = aperturas.sub(respuestas, fill_value=0).sort_index().cumsum()
    assert curva.min() >= 0 and curva.iloc[-1] == c.primera.isna().sum()
    return int(curva.max()), int(curva.idxmax())


print("Red", pico(casos))
resultado = pd.DataFrame(
    [[k, *pico(d)] for k, d in casos.groupby("canal")],
    columns=["canal", "pico", "minuto"],
)

print(resultado.to_csv(index=False), end="")
