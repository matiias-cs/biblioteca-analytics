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
elegibles = casos[casos.primera + 1440 < 60480]
mensajes = contactos.query("actor=='Cliente'").merge(
    elegibles, on="id_caso", validate="m:1"
)
validos = mensajes[(mensajes.minuto - mensajes.primera).between(1, 1440)]
tarifas = leer("motivos")


def resumir(df):
    t = df.drop_duplicates("id_caso").merge(tarifas, on="motivo", validate="m:1")
    return t.groupby("canal", as_index=False).agg(
        repiten=("id_caso", "size"),
        minutos=("minutos_extra", "sum"),
        importe=("costo_sol", "sum"),
    )


resultado = resumir(validos)
prueba = validos[validos.id_caso.duplicated()].head(1)
assert not prueba.empty
assert resultado.equals(resumir(pd.concat([validos, prueba])))
print(
    "Exceso",
    validos.merge(tarifas, on="motivo", validate="m:1").costo_sol.sum()
    - resultado.importe.sum(),
)

print(resultado.to_csv(index=False), end="")
