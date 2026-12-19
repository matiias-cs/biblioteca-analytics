import sys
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
res = []
for fase, grupo in t.groupby("fase"):
    n = len(grupo)
    altas = int(grupo.alta.sum())
    sin = n - int(grupo.valida.sum())
    objetivo = (3 * n + 3) // 4
    faltan = max(0, objetivo - altas)
    assert 0 <= altas <= altas + sin <= n
    res.append((fase, altas, altas + sin, sin, faltan))
    print(fase, "rango porcentual", 100 * altas / n, 100 * (altas + sin) / n, file=sys.stderr)
print(
    pd.DataFrame(res, columns=["fase", "minimo", "maximo", "sin_dato", "faltan"]).to_csv(
        index=False
    ),
    end="",
)
