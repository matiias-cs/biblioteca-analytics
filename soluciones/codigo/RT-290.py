from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_13"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"))


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


r = leer("recorridos").set_index("id_ruta", verify_integrity=True)
b = leer("bultos")
tasas = leer("peajes").groupby("id_ruta").peaje_cent.sum()
r["costo"] = r.fijo_cent + tasas.reindex(r.index, fill_value=0)


def repartir(por_kg):
    t = b.join(r.costo, on="id_ruta", validate="many_to_one")
    t["peso"] = t.kg if por_kg else 1
    peso_total = t.groupby("id_ruta").peso.transform("sum")
    assert t.peso.gt(0).all() and t.costo.notna().all()
    producto = t.costo * t.peso
    t["cuota"] = producto // peso_total
    t["residuo"] = producto % peso_total
    t = t.sort_values(["id_ruta", "residuo", "id_bulto"], ascending=[True, False, True])
    faltan = t.costo - t.groupby("id_ruta").cuota.transform("sum")
    t["cuota"] += t.groupby("id_ruta").cumcount().lt(faltan).astype(int)
    suma = t.groupby("id_ruta").cuota.sum()
    assert suma.eq(r.loc[suma.index, "costo"]).all()
    return t.set_index("id_bulto", verify_integrity=True).cuota


a = b.set_index("id_bulto", verify_integrity=True)
a["asignado"] = repartir(True)
a["uniforme"] = repartir(False)
assert a.asignado.sum() == a.uniforme.sum()
a["diferencia"] = a.asignado - a.uniforme
a["signo"] = a.flete_cent.lt(a.asignado) != a.flete_cent.lt(a.uniforme)
print("Ejemplo de cambio:", a.loc[a.signo].head(1).to_string())
print("Diferencia absoluta acumulada:", a.diferencia.abs().sum())
imprimir(
    a.groupby("cuenta_mu", as_index=False)[
        ["asignado", "uniforme", "diferencia", "signo"]
    ].sum()
)
