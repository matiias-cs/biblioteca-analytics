import sys
from pathlib import Path
from time import perf_counter

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_09"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


p = leer("partidas").set_index("id_grupo", verify_integrity=True)
ruta = base / "regresos.csv"
cols = ["id_grupo", "dia_relativo", "estado", "margen"]
print(pd.read_csv(ruta, nrows=5).dtypes, file=sys.stderr)


def prueba(n):
    inicio = perf_counter()
    if not set(cols) <= set(pd.read_csv(ruta, nrows=0)):
        raise ValueError("Esquema inesperado")
    lotes = (
        [pd.read_csv(ruta)]
        if n is None
        else pd.read_csv(
            ruta,
            usecols=cols,
            chunksize=n,
            dtype={
                "id_grupo": "int32",
                "margen": "int32",
                "dia_relativo": "int16",
                "estado": "string",
            },
        )
    )
    mayor = 0
    conteos = {}
    for t in lotes:
        mayor = max(mayor, t.memory_usage(index=True, deep=True).sum())
        if (
            t[cols].isna().any().any()
            or not t.id_grupo.isin(p.index).all()
            or not t.estado.isin(["Usada", "Anulada"]).all()
            or not t.dia_relativo.between(1, 28).all()
        ):
            raise ValueError("Entrada fuera de contrato")
        v = t[t.estado.eq("Usada") & t.dia_relativo.between(1, 14)]
        for k, fila in v.groupby("id_grupo").margen.agg(["size", "sum"]).iterrows():
            a, b = conteos.get(k, (0, 0))
            conteos[k] = (a + int(fila["size"]), b + int(fila["sum"]))
    g = pd.DataFrame.from_dict(conteos, orient="index", columns=["reservas", "margen"])
    y = p.join(g).fillna(0)
    y[["reservas", "margen"]] = y[["reservas", "margen"]].astype(int)
    y["vuelven"] = y.reservas.gt(0).astype(int)
    res = y.groupby("oferta")[["reservas", "vuelven", "margen"]].sum()
    print(
        "Bloque, máximo de entrada en bytes y segundos",
        n,
        mayor,
        perf_counter() - inicio,
        file=sys.stderr,
    )
    return res, y.sort_index()


res, detalle = prueba(None)
for n in [37, 154]:
    parcial, comparar = prueba(n)
    pd.testing.assert_frame_equal(res, parcial)
    pd.testing.assert_frame_equal(detalle, comparar)
print(res.to_csv(), end="")
