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

# Se usa el cierre anterior disponible al principio de cada semana.
a = s.sort_values(clave).copy()
a["previsto"] = a.groupby(["id_equipo","sede"]).demanda.shift(1)
a["metodo"] = "Anterior"
a = a.loc[a.semana.ge(17)].merge(e, on="id_equipo", validate="many_to_one")
assert len(a) == 144 and a.previsto.notna().all()
a["previsto"] = a.previsto.astype(int)
err = a.previsto-a.demanda
a["absoluto"] = err.abs()
a["costo"] = err.clip(lower=0)*a.costo_sobra+(-err).clip(lower=0)*a.costo_falta
r = pd.concat([a,d[d.semana.ge(17)]],ignore_index=True)
print(r.groupby("metodo").agg(filas=("semana","size"),demanda=("demanda","sum"),
                              absoluto=("absoluto","sum"),costo=("costo","sum")).to_csv(),end="")
