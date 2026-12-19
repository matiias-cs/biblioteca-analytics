from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_03"

o = pd.read_csv(datos / "ordenes.csv")
r = pd.read_csv(datos / "recepciones.csv")


def auditar(f):
    problemas = {
        "duplicada": f.id_recepcion.duplicated(keep=False),
        "huerfana": ~f.id_orden.isin(o.id_orden),
        "cantidad": (f.rechazadas < 0) | (f.recibidas < 0) | (f.rechazadas > f.recibidas),
    }
    return pd.DataFrame(problemas, index=f.index)


assert not auditar(r).any().any()
prueba = pd.concat([r, r.iloc[[0]]], ignore_index=True)
prueba.loc[1, "id_orden"] = -1
prueba.loc[1, "rechazadas"] = prueba.loc[1, "recibidas"] + 1
marcas = auditar(prueba)
assert marcas.sum().tolist() == [2, 1, 1]
assert marcas.any(axis=1).sum() == 3
print(prueba[marcas.any(axis=1)].join(marcas).to_string(index=False))
