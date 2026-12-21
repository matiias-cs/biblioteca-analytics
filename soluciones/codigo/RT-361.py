from pathlib import Path

import pandas as pd

carpeta = Path(__file__).resolve().parents[2] / "datos" / "csv_16"


def leer(nombre):
    return pd.read_csv(carpeta / (nombre + "_rp.csv"), keep_default_na=False)


historial = leer("capturas")
v = (
    historial.sort_values(["rev", "evento"])
    .drop_duplicates("orden", keep="last")
    .copy()
)
v["local_rp"] = v.sede_txt.str.strip().str.upper()
v["clave_rp"] = v.tipo_txt.str.strip().str.upper()
v["cambio_sede"] = v.sede_txt.ne(v.local_rp)
v["cambio_tipo"] = v.tipo_txt.ne(v.clave_rp)
v["ambos"] = v.cambio_sede & v.cambio_tipo
sedes = leer("sedes")
v = v.merge(sedes, on="local_rp", how="left", validate="many_to_one").merge(
    leer("alias"), on="clave_rp", how="left", validate="many_to_one"
)
print(v[["id_sucursal", "id_servicio"]].isna().sum())
try:
    v.merge(pd.concat([sedes, sedes.head(1)]), on="local_rp", validate="many_to_one")
except pd.errors.MergeError:
    print("Se detectó el duplicado deliberado")
else:
    raise AssertionError("El catálogo ambiguo no fue rechazado")
print(
    v.groupby("lote", as_index=False)
    .agg(
        filas=("orden", "size"),
        cambio_sede=("cambio_sede", "sum"),
        cambio_tipo=("cambio_tipo", "sum"),
        ambos=("ambos", "sum"),
    )
    .to_csv(index=False),
    end="",
)
