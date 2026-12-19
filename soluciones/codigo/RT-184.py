from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_06"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


m = leer("movimientos")
p = leer("pulseras")


def validar(t, padron):
    necesarias = {
        "id_mov",
        "id_pulsera",
        "soles",
        "lote",
        "tipo",
        "minuto",
        "rubro",
        "referencia",
    }
    if not necesarias.issubset(t.columns):
        raise ValueError("Columnas ausentes")
    if t[sorted(necesarias)].isna().any().any() or not t.soles.gt(0).all():
        raise ValueError("Campos incompletos o importe incorrecto")
    if not t.id_pulsera.isin(padron.id_pulsera).all():
        raise ValueError("Pulsera desconocida")
    if t.id_mov.duplicated().any():
        raise ValueError("Clave repetida")
    signo = t.tipo.map({"Compra": 1, "Reembolso": -1, "Envia": 0, "Recibe": 0, "Recarga": 0})
    if signo.isna().any():
        raise ValueError("Tipo desconocido")
    return (
        t.assign(neto=t.soles * signo)
        .groupby("lote")
        .agg(filas=("id_mov", "size"), claves=("id_mov", "nunique"), neto=("neto", "sum"))
    )


res = validar(m, p)
# Reproduce una sustitución que conserva el total de filas.
alterada = m.copy()
alterada.loc[alterada.id_mov == 3004, :] = (
    m.query("lote==6 and id_mov!=3004").iloc[0].to_numpy()
)
assert len(alterada) == len(m) and alterada.id_mov.nunique() == 3602
try:
    validar(alterada, p)
except ValueError as e:
    assert str(e) == "Clave repetida"
else:
    raise AssertionError("Se aceptó una copia incorrecta")
print(res.to_csv(), end="")
