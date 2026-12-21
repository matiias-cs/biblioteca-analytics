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
pd.testing.assert_frame_equal(v, clasificar(h.sample(frac=1, random_state=8), s, a))
copia = h.iloc[[0]].copy()
copia["evento"] = int(h.evento.max()) + 1
repetido = clasificar(pd.concat([h, copia]), s, a)
pd.testing.assert_series_equal(v.motivo, repetido.motivo)
copia["tipo_txt"] = "CAMBIO"
try:
    clasificar(pd.concat([h, copia]), s, a)
except ValueError as exc:
    assert "Conflicto" in str(exc)
else:
    raise AssertionError("Faltó detectar el conflicto")
ejemplo = h.iloc[[0]].assign(
    sede_txt=" t01 ",
    tipo_txt=" dX ",
    min_txt="600",
    dia_txt="03/05/2026",
    estado_rp="OK",
)
assert clasificar(ejemplo, s, a).valida.all()
assert clasificar(ejemplo.assign(min_txt="601"), s, a).tiempo.all()
assert clasificar(ejemplo.assign(dia_txt="31/04/2026"), s, a).fecha.all()
assert v.loc[v.orden == 452, "fallos"].item() == 3
resumen = v.groupby("lote", as_index=False).agg(
    filas=("orden", "size"),
    valida=("valida", "sum"),
    rechazo=("rechazo", "sum"),
    multiples=("multiples", "sum"),
)
print(resumen.to_csv(index=False), end="")
