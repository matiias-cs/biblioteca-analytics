from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_06"

e = pd.read_csv(datos / "equipos.csv")
s = pd.read_csv(datos / "solicitudes.csv")
z = pd.read_csv(datos / "pronosticos.csv")
clave = ["id_equipo","sede","semana"]
version = clave + ["metodo"]
assert not s.duplicated(clave).any() and e.id_equipo.is_unique
assert not z.duplicated(version+["desfase"]).any()


def resolver(z):
    unicos = z.sort_values("desfase").drop_duplicates(version, keep="last")
    d = unicos.merge(s, on=clave, validate="many_to_one").merge(e, on="id_equipo", validate="many_to_one")
    assert len(d) == len(unicos) == 2*len(s) and set(d.metodo) == {"Eco","Cima"}
    d["error"] = d.previsto-d.demanda
    d["absoluto"] = d.error.abs()
    d["costo"] = d.error.clip(lower=0)*d.costo_sobra + (-d.error).clip(lower=0)*d.costo_falta
    return d


d = resolver(z.loc[z.desfase < 0])

def comparar(f):
    return f.groupby("metodo").absoluto.sum()


v = resolver(z)
prueba = z.copy()
prueba.loc[prueba.desfase.ge(0), "previsto"] += 1000
pd.testing.assert_series_equal(comparar(d), comparar(resolver(prueba[prueba.desfase.lt(0)])))
assert not comparar(v).equals(comparar(resolver(prueba)))
out = pd.DataFrame({"valido":comparar(d),"con_futuro":comparar(v)})
out["diferencia"] = out.valido-out.con_futuro
print(out.to_csv(),end="")
