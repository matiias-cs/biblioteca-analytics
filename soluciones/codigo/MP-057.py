import argparse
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
t = t[t.cohorte.le(10) & ~(t.baja & t.meses.eq(1))].copy()
u = leer("uso_es").rename(columns={"mes": "cohorte"})
# Solo se permite conocer el uso del mes de alta para producir la señal.
t = t.merge(u, on=["id_socio", "cohorte"], how="left", validate="one_to_one")
t["fase"] = t.cohorte.le(7).map({True: "Desarrollo", False: "Prueba"})
t["alerta"] = t.sesiones.fillna(0).eq(0)
# Las bajas futuras intervienen solo en la evaluación de esa señal.
objetivo = t.baja & t.meses.le(3)
t["acierto"] = t.alerta & objetivo
t["falsa"] = t.alerta & ~objetivo
t["omitida"] = ~t.alerta & objetivo
s = t.groupby("fase", as_index=False).agg(
    altas=("id_socio", "size"),
    alerta=("alerta", "sum"),
    acierto=("acierto", "sum"),
    falsa=("falsa", "sum"),
    omitida=("omitida", "sum"),
)
print("Precisión:", (s.acierto / s.alerta).to_list())
print("Sensibilidad:", (s.acierto / (s.acierto + s.omitida)).to_list())
imprimir(s)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--salida", type=Path, help="Carpeta nueva para los CSV de análisis"
    )
    carpeta = parser.parse_args().salida
    if carpeta is not None:
        carpeta.mkdir(parents=True, exist_ok=False)
        s.to_csv(carpeta / "Evaluacion.csv", index=False)
