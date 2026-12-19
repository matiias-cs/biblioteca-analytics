from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_04"

c = pd.read_csv(datos / "compras.csv")
i = pd.read_csv(datos / "impactos.csv")
medios = pd.read_csv(datos / "medios.csv").set_index("canal", verify_integrity=True)
assert c.id_compra.is_unique and i.id_impacto.is_unique
assert i.canal.isin(medios.index).all()
v = c.loc[c.estado == "Valida"].copy()
def resolver(ventas, impactos):
    orden = impactos.sort_values(["hora_impacto","id_impacto"])
    f = pd.merge_asof(ventas.sort_values("hora_compra"), orden, by="persona",
                      left_on="hora_compra", right_on="hora_impacto",
                      tolerance=72, direction="backward")
    f["canal"] = f.canal.fillna("SinAtribuir")
    f["id_impacto"] = f.id_impacto.fillna(-1).astype(int)
    return f.set_index("id_compra")[["importe","canal","id_impacto"]].sort_index()


def actualizar(actual, ventas, historico, lote):
    candidato = pd.concat([historico, lote], ignore_index=True).drop_duplicates()
    if not candidato.id_impacto.is_unique:
        raise ValueError("El lote contradice un impacto anterior.")
    pares = ventas.merge(lote, on="persona")
    claves = pares.loc[(pares.hora_compra-pares.hora_impacto).between(0,72), "id_compra"].unique()
    if len(claves) == 0:
        return actual.copy(), candidato, claves
    nuevo = resolver(ventas[ventas.id_compra.isin(claves)], candidato)
    res = pd.concat([actual.drop(index=claves),nuevo]).sort_index()
    assert res.index.is_unique and len(res)==len(actual)
    return res,candidato,claves


tardios = i[i.id_impacto % 10 == 0]
iniciales = i[i.id_impacto % 10 != 0]
antes = resolver(v, iniciales)
despues, completo, claves = actualizar(antes, v, iniciales, tardios)
pd.testing.assert_frame_equal(despues, resolver(v,i))
otra, _, _ = actualizar(despues, v, completo, tardios)
pd.testing.assert_frame_equal(despues, otra)
print("A revisar", len(claves), "Cambia impacto", (antes.id_impacto!=despues.id_impacto).sum(),
      "Cambia canal", (antes.canal!=despues.canal).sum())
print(pd.concat([antes.groupby("canal").importe.sum().rename("antes"),
                 despues.groupby("canal").importe.sum().rename("despues")],axis=1))
