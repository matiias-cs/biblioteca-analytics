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

def validar(z):
    if z.duplicated(version+["desfase"]).any():
        raise ValueError("Versión repetida")
    req = s[clave].merge(pd.DataFrame({"metodo":["Eco","Cima"]}), how="cross")
    disponibles = z.loc[z.desfase.lt(0), version].drop_duplicates()
    comp = req.merge(disponibles, on=version, how="outer", indicator=True, validate="one_to_one")
    return comp.loc[comp._merge.ne("both")]


assert validar(z).empty
elegida = d.loc[d.desfase.eq(-7)].iloc[0]
mask = z[version].eq(elegida[version],axis="columns").all(axis=1) & z.desfase.eq(-7)
assert mask.sum() == 1 and len(validar(z.loc[~mask])) == 1
duplicado = pd.concat([z,z.iloc[[0]]])
try:
    validar(duplicado)
except ValueError:
    pass
else:
    raise AssertionError("Se aceptó una versión duplicada")
out = d.assign(sin_revision=d.desfase.eq(-7)).groupby("sede").agg(
    elegidas=("metodo","size"), sin_revision=("sin_revision","sum"))
print(out.to_csv(),end="")
