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


def convertir(s):
    fechas = pd.Series(pd.NaT, index=s.index, dtype="datetime64[ns]")
    for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
        t = pd.to_datetime(s, format=fmt, errors="coerce")
        fechas = fechas.fillna(t.where(t.dt.strftime(fmt) == s))
    return fechas


prueba = convertir(pd.Series(["03/05/2026", "31/04/2026", "2026-05-29"]))
assert prueba.iloc[0] == pd.Timestamp("2026-05-03") and pd.isna(prueba.iloc[1])
assert prueba.iloc[2] > pd.Timestamp("2026-05-28")
fecha = convertir(v.dia_txt)
v["vacia"] = v.dia_txt.eq("")
v["imposible"] = fecha.isna() & ~v.vacia
v["fuera"] = fecha.notna() & ~fecha.between("2026-05-01", "2026-05-28")
print(
    v.groupby("lote", as_index=False)[["vacia", "imposible", "fuera"]]
    .sum()
    .to_csv(index=False),
    end="",
)
