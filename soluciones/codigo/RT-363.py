from pathlib import Path

import pandas as pd

carpeta = Path(__file__).resolve().parents[2] / "datos" / "csv_16"


def leer(nombre):
    return pd.read_csv(carpeta / (nombre + "_rp.csv"), keep_default_na=False)


def convertir(s):
    fechas = pd.Series(pd.NaT, index=s.index, dtype="datetime64[ns]")
    for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
        t = pd.to_datetime(s, format=fmt, errors="coerce")
        fechas = fechas.fillna(t.where(t.dt.strftime(fmt) == s))
    return fechas


def clasificar(historial, sedes, servicios):
    # Un reenvío idéntico es admisible. Los conflictos exigen investigación.
    contenido = ["sede_txt", "tipo_txt", "dia_txt", "min_txt", "estado_rp"]
    if (
        historial.groupby(["orden", "rev"])[contenido]
        .nunique(dropna=False)
        .gt(1)
        .any()
        .any()
    ):
        raise ValueError("Conflicto de revisión")
    if not sedes.local_rp.is_unique or not servicios.clave_rp.is_unique:
        raise ValueError("Catálogo ambiguo")
    v = (
        historial.sort_values(["rev", "evento"])
        .drop_duplicates("orden", keep="last")
        .sort_values("orden", ignore_index=True)
        .copy()
    )
    fecha = convertir(v.dia_txt)
    minutos = pd.to_numeric(v.min_txt, errors="coerce")
    errores = pd.DataFrame(
        {
            "anulada": v.estado_rp.eq("ANULADA"),
            "sede": ~v.sede_txt.str.strip().str.upper().isin(sedes.local_rp),
            "servicio": ~v.tipo_txt.str.strip().str.upper().isin(servicios.clave_rp),
            "fecha": ~fecha.between("2026-05-01", "2026-05-28"),
            "tiempo": ~(minutos.between(1, 600) & minutos.mod(1).eq(0)),
        }
    )
    v["fallos"] = errores.sum(axis=1)
    v["motivo"] = errores.idxmax(axis=1).where(v.fallos.gt(0), "valida")
    v["multiples"] = v.fallos.gt(1)
    v["valida"] = v.fallos.eq(0)
    v["rechazo"] = ~v.valida
    return v.join(errores)


h = leer("capturas")
s = leer("sedes")
a = leer("alias")
v = clasificar(h, s, a)
causas = v[["tiempo", "fecha", "sede", "servicio", "anulada"]]
alterno = causas.idxmax(axis=1).where(causas.any(axis=1), "valida")
assert (alterno.eq("valida") == v.valida).all()
assert alterno.ne(v.motivo).any()
resumen = v.groupby("motivo", as_index=False).agg(
    filas=("orden", "size"), fallos=("fallos", "sum"), multiples=("multiples", "sum")
)
print(resumen.to_csv(index=False), end="")
