from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_06"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


m = leer("movimientos")
p = leer("pulseras")

assert m.id_mov.is_unique
t = m.merge(p[["id_pulsera", "pase"]], on="id_pulsera", validate="many_to_one")
assert len(t) == len(m)
t["clave"] = t.pase + "-" + (t.minuto // 60).astype(str)
t["neto"] = (
    t.tipo.map({"Compra": 1, "Reembolso": -1, "Recarga": 0, "Envia": 0, "Recibe": 0})
    * t.soles
)
assert t.neto.notna().all()


def resumir(v):
    return v.groupby("clave").neto.sum().sort_index()


previo = resumir(t[t.lote <= 5])
ultimo = t[t.lote == 6]
claves = ultimo.clave.unique()


def actualizar(actual, historia, entrada):
    claves = entrada.clave.unique()
    todo = pd.concat([historia, entrada]).drop_duplicates()
    if todo.id_mov.duplicated().any():
        raise ValueError("Un identificador tiene dos contenidos")
    nuevo = resumir(todo[todo.clave.isin(claves)])
    return pd.concat([actual[~actual.index.isin(claves)], nuevo]).sort_index(), todo


final, registro = actualizar(previo, t[t.lote <= 5], ultimo)
segunda, _ = actualizar(final, registro, ultimo)
pd.testing.assert_series_equal(final, resumir(t))
pd.testing.assert_series_equal(segunda, final)
out = pd.DataFrame({"previo": previo, "cambio": final - previo, "neto": final})
print(out.loc[claves].sort_index().to_csv(), end="")
