from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_17"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


clips = leer("clips_li")


def matriz(q, u):
    s = q.puntaje.ge(u)
    a = q.defecto.eq(1)
    return (
        q.assign(vp=s & a, fp=s & ~a, fn=~s & a, vn=~s & ~a)
        .groupby("idioma")[["vp", "fp", "fn", "vn"]]
        .sum()
    )


def ratio(a, b):
    return a / b if b else None


cal = clips.query("dia<=10")
for u in [70, 105]:
    m = matriz(cal, u)
    vp, fp, fn, vn = m.sum()
    assert vp + fp + fn + vn == len(cal)
    precision = ratio(vp, vp + fp)
    sensibilidad = ratio(vp, vp + fn)
    if u == 105:
        assert precision is None and sensibilidad == 0
print(matriz(cal, 70).to_csv(), end="")
