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
t = t.merge(leer("planes_es"), on="plan_es", validate="many_to_one").merge(
    leer("canales_es"), on="origen", validate="many_to_one"
)
t["inicial"] = t.cac_sol + 6 * t.grupo.eq("Guia").astype(int)
t["aporte_mes"] = t.cuota_sol - t.costo_sol
t = t.loc[t.cohorte <= 7].copy()
for edad in [3, 6]:
    t[f"cobros{edad}"] = t.meses.clip(upper=edad)
    t[f"ret{edad}"] = ~(t.baja & t.meses.le(edad))
    t[f"neto{edad}"] = t[f"cobros{edad}"] * t.aporte_mes - t.inicial
s = t.groupby("grupo", as_index=False).agg(
    altas=("id_socio", "size"),
    retenidos=("ret3", "sum"),
    ret=("ret6", "sum"),
    n3=("neto3", "sum"),
    resultado=("neto6", "sum"),
)
imprimir(s)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--salida", type=Path, help="Carpeta nueva para los CSV de análisis"
    )
    carpeta = parser.parse_args().salida
    if carpeta is not None:
        carpeta.mkdir(parents=True, exist_ok=False)
        t.to_csv(carpeta / "Horizontes.csv", index=False)
