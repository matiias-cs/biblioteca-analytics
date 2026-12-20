from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_12"


def leer(nombre):
    return pd.read_csv(datos / (nombre + ".csv"))


registro = leer("registro_sol")
salida = []
for lote in range(1, 6):
    previo = registro.loc[registro.lote <= lote]
    marca = previo.id_evento.max()
    instante = previo.instante.max()
    ultimo = registro.instante.eq(instante)
    por_par = (registro.instante > instante) | (ultimo & (registro.id_evento > marca))
    por_id = registro.id_evento > marca
    assert por_par.equals(por_id)
    faltan = (por_id & (registro.instante <= instante)).sum()
    salida.append([lote, marca, instante, faltan])
resultado = pd.DataFrame(salida, columns=["lote", "hasta_id", "etiqueta", "omitidas"])

print(resultado.to_csv(index=False), end="")
