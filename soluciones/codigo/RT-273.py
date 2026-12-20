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
for fase in pesos.index:
    cambio = ((tasas.loc["Despues"] - tasas.loc["Antes"]) * pesos.loc[fase]).sum()
    composicion = observadas.loc["Despues"] - observadas.loc["Antes"] - cambio
    print(fase, "cambio y composición en puntos", 100 * cambio, 100 * composicion)
print("Tasas con ambos esquemas de pesos", 100 * tasas.dot(pesos.T))
resultado = pd.DataFrame(
    {
        "fase": n.index,
        "simples": n.Simple,
        "cumplen_s": resumen.a_tiempo.unstack().Simple,
        "complejas": n.Compleja,
        "cumplen_c": resumen.a_tiempo.unstack().Compleja,
    }
)

print(resultado.to_csv(index=False), end="")
