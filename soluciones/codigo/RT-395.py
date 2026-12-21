from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_17"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


clips = leer("clips_li")

datos = clips.merge(leer("idiomas_li"), validate="m:1", on="idioma")


def evaluar(q, s):
    vp = int(q.loc[s, "defecto"].sum())
    faltan = (~s) & q.defecto.eq(1)
    penal = int(q.loc[faltan, "omision"].sum())
    n = int(s.sum())
    return {
        "revisados": n,
        "vp": vp,
        "fp": n - vp,
        "fn": int(faltan.sum()),
        "omite": penal,
        "total": 3 * n + penal,
    }


def candidatos(q):
    return pd.DataFrame(
        [dict(umbral=u, **evaluar(q, q.puntaje >= u)) for u in range(0, 106, 5)]
    )


def elegir(t, cupo):
    return (
        t.loc[t.revisados <= cupo]
        .sort_values(["total", "revisados", "umbral"], ascending=[True, True, False])
        .iloc[0]
    )


cal = candidatos(datos.query("dia<=10"))

decision = elegir(cal, 280)
posterior = datos.query("dia>10")
prueba = evaluar(posterior, posterior.puntaje >= decision.umbral)
assert prueba["revisados"] <= 280 and prueba["total"] == 3681
print(cal.to_csv(index=False), end="")
