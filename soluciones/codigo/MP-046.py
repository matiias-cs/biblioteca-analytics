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
casos = casos[casos.inicio + 30 < 60480].copy()
casos["fase"] = (casos.inicio < 21 * 1440).map({True: "Antes", False: "Despues"})
casos["puntual"] = casos.primera <= (casos.inicio + 30)
resumen = casos.groupby(["fase", "motivo"]).puntual.agg(madura="size", a_tiempo="sum")
n = resumen.madura.unstack()
pesos = n.div(n.sum(axis=1), axis=0)
tasas = resumen.a_tiempo.unstack() / n
observadas = (tasas * pesos).sum(axis=1)
assert tasas.notna().all().all()


def proyectar(fase, p):
    t = tasas.loc[fase]
    return p * t.Simple + (1 - p) * t.Compleja


escenarios = pd.DataFrame({"peso": range(0, 101, 5)})
for fase in n.index:
    escenarios[fase] = proyectar(fase, escenarios.peso / 100)
    assert escenarios.loc[0, fase] == tasas.loc[fase, "Compleja"]
    assert escenarios.loc[20, fase] == tasas.loc[fase, "Simple"]
print(escenarios)
d = tasas.loc["Despues"]
print(
    "Porcentaje para igualar la tasa inicial",
    100 * (observadas.Antes - d.Compleja) / (d.Simple - d.Compleja),
)
resultado = resumen.reset_index()
resultado["clave"] = resultado.fase + "-" + resultado.motivo
resultado = resultado[["clave", "madura", "a_tiempo"]]

print(resultado.to_csv(index=False), end="")
