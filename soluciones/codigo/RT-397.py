from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_17"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


clips = leer("clips_li")

datos = clips.merge(leer("idiomas_li"), validate="m:1", on="idioma")

q = datos.query("dia>10").copy()


def seleccionar(tabla, ponderar):
    p = tabla.puntaje * tabla.omision if ponderar else tabla.puntaje
    return (
        tabla.assign(prioridad=p)
        .sort_values(["prioridad", "clip_id"], ascending=[False, True])
        .head(280)
        .clip_id
    )


def evaluar(tabla, lista):
    s = tabla.clip_id.isin(lista)
    a = tabla.defecto.eq(1)
    fn = a & ~s
    return (
        tabla.assign(
            revisados=s, vp=s & a, fn=fn, total=s.astype(int) * 3 + fn * tabla.omision
        )
        .groupby("idioma")[["revisados", "vp", "fn", "total"]]
        .sum()
    )


entradas = q.drop(columns="defecto")
a, b = [evaluar(q, seleccionar(entradas, w)) for w in (False, True)]
assert a.total.sum() - b.total.sum() == 378
print(b.to_csv(), end="")
