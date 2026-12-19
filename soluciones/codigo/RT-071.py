from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_04"

m = pd.read_csv(datos / "matriculas.csv")
i = pd.read_csv(datos / "intentos.csv")
assert m.id_matricula.is_unique and i.id_intento.is_unique
assert i.id_matricula.isin(m.id_matricula).all()
v = i.loc[(i.valido == 1) & i.minuto.between(0, 40319)].copy()
clave = ["id_matricula", "modulo"]
def resolver(f):
    f = f.sort_values(["minuto", "id_intento"])
    notas = f.groupby(clave).nota.agg(["first", "last", "max"])
    ok = notas.ge(70).groupby(level=0).sum().eq(4).astype(int)
    return ok.reindex(m.id_matricula, fill_value=0)


res = resolver(v)
pd.testing.assert_frame_equal(res, resolver(v.sample(frac=1, random_state=83)))
assert (res["max"] >= res["last"]).all()
salida = m.join(res, on="id_matricula").groupby("grupo")[["first", "last", "max"]].sum()
salida.columns = ["primera", "ultima", "mejor"]
print(salida.to_csv(), end="")
print("Pierden la certificación de primera a última:", ((res["first"] == 1) & (res["last"] == 0)).sum())
