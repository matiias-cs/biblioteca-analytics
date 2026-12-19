from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_03"

from timeit import repeat

m = pd.read_csv(datos / "contratos.csv")
copias = 20
partes = [m.assign(id_cuenta=m.id_cuenta + i * 1800) for i in range(copias)]
datos_grandes = pd.concat(partes, ignore_index=True)


def por_grupo(f):
    idx = f.groupby("id_cuenta").cierre.idxmax()
    return f.loc[idx].sort_values("id_cuenta").reset_index(drop=True)


def por_orden(f):
    return (f.sort_values(["id_cuenta", "cierre"])
             .drop_duplicates("id_cuenta", keep="last").reset_index(drop=True))


for f in (m, datos_grandes):
    assert not f.duplicated(["id_cuenta", "cierre"]).any()
    pd.testing.assert_frame_equal(por_grupo(f), por_orden(f))
    for fn in (por_grupo, por_orden):
        tiempos = repeat(lambda: fn(f), number=1, repeat=7)
        print(len(f), fn.__name__, "mediana ms", round(sorted(tiempos)[3] * 1000, 3))
    print(por_grupo(f).cierre.value_counts().sort_index())
