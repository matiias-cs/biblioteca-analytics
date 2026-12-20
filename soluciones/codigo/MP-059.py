import argparse
import json
from copy import deepcopy
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_15"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"), dtype={"lectura": "string"})


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


entrada = datos.parents[1] / "azure" / "15" / "entrada"
archivos = sorted(entrada.glob("lote=*/envios.jsonl"))
assert len(archivos) == 4
confirmados = {}


def recibir(registros):
    lote = registros[0]["lote"]
    assert all(r["lote"] == lote for r in registros)
    if lote in confirmados:
        return "reenvio" if registros == confirmados[lote] else "conflicto"
    confirmados[lote] = deepcopy(registros)
    return "alta"


for archivo in archivos:
    filas = [json.loads(s) for s in archivo.read_text(encoding="utf8").splitlines()]
    assert recibir(filas) == "alta"
assert recibir(filas) == "reenvio"
cambio = deepcopy(filas)
cambio[0]["bandejas"][0]["lectura"] = "0.001"
assert recibir(cambio) == "conflicto"
cabeceras = []
detalle = []
for grupo in confirmados.values():
    for r in grupo:
        cabeceras.append({k: v for k, v in r.items() if k != "bandejas"})
        for pos, item in enumerate(r["bandejas"], 1):
            detalle.append(dict(id_envio=r["id_envio"], posicion=pos, **item))
e = pd.DataFrame(cabeceras)
b = pd.DataFrame(detalle).astype({"lectura": "string", "tara_g": "Int64"})


def ordenar(t, clave):
    assert not t.duplicated(clave).any()
    return t.sort_values(clave, ignore_index=True)


for df, referencia, clave in [
    (e, leer("envios_ra"), ["id_envio"]),
    (b, leer("bandejas_ra").astype({"tara_g": "Int64"}), ["id_envio", "posicion"]),
]:
    pd.testing.assert_frame_equal(ordenar(df, clave), ordenar(referencia, clave))
e["vacios"] = ~e.id_envio.isin(b.id_envio)
cab = e.groupby("lote").agg(envios=("id_envio", "size"), vacios=("vacios", "sum"))
det = (
    b.merge(e, validate="many_to_one")
    .groupby("lote")
    .agg(posiciones=("posicion", "size"), nulos=("tara_g", lambda v: v.isna().sum()))
)
imprimir(
    cab.join(det).reset_index()[["lote", "envios", "posiciones", "nulos", "vacios"]]
)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--salida", type=Path, help="Carpeta nueva para los CSV de análisis"
    )
    carpeta = parser.parse_args().salida
    if carpeta is not None:
        carpeta.mkdir(parents=True, exist_ok=False)
        b.to_csv(carpeta / "bandejas.csv", index=False)
        e.drop(columns="vacios").to_csv(carpeta / "envios.csv", index=False)
