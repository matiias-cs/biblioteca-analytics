from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_14"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


t = leer("socios_es").merge(
    leer("bajas_es"), on="id_socio", how="left", validate="one_to_one"
)
t["meses"] = t.mes_baja.fillna(12).astype(int) - t.cohorte + 1
t["baja"] = t.mes_baja.notna()
assert t.meses.gt(0).all()
filas = []
curva = []
s = 1.0
for edad in range(1, 13):
    n = int((t.meses >= edad).sum())
    fin = t.meses.eq(edad)
    d = int((fin & t.baja).sum())
    c = int((fin & ~t.baja).sum())
    if n == 0:
        break
    s *= 1 - d / n
    curva.append(s)
    filas.append([edad, n, d, c, n - d - c])
    assert n - d - c == t.meses.gt(edad).sum()
print("Retención acumulada en porcentaje:", [round(x * 100, 2) for x in curva])
# Para dibujar la curva, activa las siguientes tres líneas con matplotlib instalado.
# import matplotlib.pyplot as plt
# plt.step(range(len(curva)+1),[1.0]+curva,where='post')
# plt.show()
imprimir(pd.DataFrame(filas, columns=["edad", "riesgo", "bajas", "censuras", "siguen"]))
