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
v["nuevo"] = v.kwh.clip(upper=v.cupo) * v.tarifa_cent + v.extra
assert mejora(0).eq(0).all() and (mejora(20) <= 2 * mejora(10)).all()
assert v.loc[v.estado.eq("Anulada"), "extra"].eq(0).all()
curva = pd.Series({k: int(mejora(k).sum()) for k in (0, 5, 10, 20)}, name="mejora_cent")
print(curva)
resultado = v.groupby("zona", as_index=False)[["nuevo", "extra"]].sum()

print(resultado.to_csv(index=False), end="")
