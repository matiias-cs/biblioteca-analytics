from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_12"


def leer(nombre):
    return pd.read_csv(datos / (nombre + ".csv"))


v = (
    leer("registro_sol")
    .sort_values("id_evento")
    .drop_duplicates(["id_planta", "dia"], keep="last")
)
v = v.merge(leer("plantas"), on="id_planta", validate="m:1")


def mejora(aumento):
    if not isinstance(aumento, int) or aumento < 0:
        raise ValueError("El aumento debe ser un entero no negativo.")
    return (v.kwh - v.cupo).clip(lower=0, upper=aumento) * v.tarifa_cent


v["extra"] = mejora(10)
candidatas = (
    v.groupby(["zona", "id_planta"], as_index=False)
    .extra.sum()
    .sort_values(["extra", "id_planta"], ascending=[False, True])
)
resultado = candidatas.drop_duplicates("zona").sort_values("zona").copy()
resultado["neto"] = resultado.extra - 3000
print(
    "Costo de exigir representación:",
    candidatas.head(3).extra.sum() - resultado.extra.sum(),
)
print("Fracción para cubrir cuotas:", 9000 / resultado.extra.sum())

print(resultado.to_csv(index=False), end="")
