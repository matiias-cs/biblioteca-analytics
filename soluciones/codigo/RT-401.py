from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_17"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


clips = leer("clips_li")


def conteos(q):
    return q.groupby("idioma").defecto.agg(clips="size", defectos="sum")


t = conteos(clips.query("dia<=10")).join(
    conteos(clips.query("dia>10")), lsuffix="_cal", rsuffix="_ev"
)
previo = t.defectos_cal.sum() / t.clips_cal.sum()
mezcla = (t.defectos_cal / t.clips_cal * t.clips_ev).sum() / t.clips_ev.sum()
nuevo = t.defectos_ev.sum() / t.clips_ev.sum()
efecto_mezcla = 100 * (mezcla - previo)
efecto_interno = 100 * (nuevo - mezcla)
assert round(efecto_mezcla + efecto_interno, 2) == 12.2
print(t.to_csv(), end="")
