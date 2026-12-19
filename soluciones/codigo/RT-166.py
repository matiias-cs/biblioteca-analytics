from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_08"

v = pd.read_csv(datos / "visitas.csv")
o = pd.read_csv(datos / "opiniones.csv")


def cierre(v, o):
    assert v.id_visita.is_unique and o.id_opinion.is_unique
    assert o.id_visita.isin(v.id_visita).all()
    assert (
        (o.estado.eq("Enviada") & o.nota.between(1, 5))
        | (o.estado.eq("Retirada") & o.nota.eq(0))
    ).all()
    orden = o.sort_values(["id_visita", "minuto", "id_opinion"])
    ult = orden.drop_duplicates("id_visita", keep="last")
    t = v.merge(ult, on="id_visita", how="left", validate="one_to_one")
    t["valida"] = t.estado.eq("Enviada").astype(int)
    t["alta"] = t.nota.ge(4).astype(int)
    return t


t = cierre(v, o)
otra = cierre(v, o.sample(frac=1, random_state=88))
pd.testing.assert_frame_equal(t, otra)
assert t.loc[t.id_visita == 33, "nota"].item() == 5
assert t.loc[t.id_visita == 166, "valida"].item() == 0
primera = o.sort_values(["id_visita", "minuto", "id_opinion"]).drop_duplicates("id_visita")
t = t.merge(
    primera[["id_visita", "nota"]].rename(columns={"nota": "primera"}),
    how="left",
    on="id_visita",
)
t["suben"] = ((t.primera < 4) & (t.alta == 1)).astype(int)
t["bajan"] = ((t.primera >= 4) & (t.alta == 0) & (t.valida == 1)).astype(int)
t["igual"] = t.valida - t.suben - t.bajan
print(t.groupby("fase")[["suben", "bajan", "igual"]].sum().to_csv(), end="")
