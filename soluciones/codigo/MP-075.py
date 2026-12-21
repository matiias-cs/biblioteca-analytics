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

import argparse

decisiones = {n: elegir(cal, n) for n in [150, 200, 250, 280, 300, 350, 400, 500, 1000]}
posterior = datos.query("dia>10").sort_values(
    ["puntaje", "clip_id"], ascending=[False, True]
)
salida = []
for cupo, d in decisiones.items():
    s = posterior.puntaje >= d.umbral
    v = evaluar(posterior, s)
    post = evaluar(posterior, s & (s.cumsum() <= cupo))
    assert post["revisados"] <= cupo
    salida.append(
        {
            "cupo": cupo,
            "umbral": d.umbral,
            "costo_cal": d.total,
            "revisados": v["revisados"],
            "total": v["total"],
            "desborde": max(0, v["revisados"] - cupo),
            "revisados_final": post["revisados"],
            "total_final": post["total"],
        }
    )
resultado = pd.DataFrame(salida)
print(resultado.iloc[:, :6].to_csv(index=False), end="")
p = argparse.ArgumentParser()
p.add_argument(
    "--salida",
    type=Path,
    help="Directorio nuevo para el registro y el costo tras el recorte",
)
ruta = p.parse_args().salida
if ruta:
    ruta.mkdir(parents=True, exist_ok=False)
    resultado.iloc[:, :3].to_csv(ruta / "decisiones.csv", index=False)
    resultado.to_csv(ruta / "contingencia.csv", index=False)
