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

def fijar(entrenamiento):
    assert entrenamiento.semana.max() <= 16
    costes = entrenamiento.groupby(["familia","metodo"]).costo.sum().reset_index()
    return (costes.sort_values(["familia","costo","metodo"])
            .drop_duplicates("familia")[["familia","metodo"]])


regla = fijar(d[d.semana.le(16)])
alternativa = d.copy()
alternativa.loc[alternativa.semana.gt(16), "costo"] += 10000
pd.testing.assert_frame_equal(regla, fijar(alternativa[alternativa.semana.le(16)]))
prueba = d[d.semana.gt(16)].merge(regla, on=["familia","metodo"], validate="many_to_one")
assert len(prueba)==144 and not prueba.duplicated(clave).any()
prueba["faltantes"] = (-prueba.error).clip(lower=0)
out = prueba.groupby("semana").agg(costo=("costo","sum"),demanda=("demanda","sum"),
                                   faltantes=("faltantes","sum"))
print(out.to_csv(),end="")
