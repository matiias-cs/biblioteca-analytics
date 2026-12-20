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
assert t.aporte_mes.gt(0).all()
edad = (t.inicial + t.aporte_mes - 1) // t.aporte_mes
t["recuperados"] = edad.le(t.meses)
t["cerrados"] = ~t.recuperados & t.baja
t["abiertos"] = ~t.recuperados & ~t.baja
t["en_dos"] = t.recuperados & edad.le(2)
assert t[["recuperados", "cerrados", "abiertos"]].sum(axis=1).eq(1).all()
imprimir(
    t.groupby("origen", as_index=False).agg(
        altas=("id_socio", "size"),
        recuperados=("recuperados", "sum"),
        cerrados=("cerrados", "sum"),
        abiertos=("abiertos", "sum"),
        en_dos=("en_dos", "sum"),
    )
)
