from itertools import combinations
from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_09"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


l = leer("lavados")
c = leer("cambios")

campos = ["dia_servicio", "id_local", "importe", "costo", "canal"]


def cargar(base_actual, vistos, lote):
    # Se trabaja en copias. Una excepción deja intacta la versión anterior.
    activos = base_actual.copy()
    procesados = vistos.copy()
    for fila in lote.sort_values(["secuencia", "id_fila"]).itertuples(index=False):
        clave = fila.id_ticket
        datos = tuple(getattr(fila, k) for k in campos)
        evento = (fila.op, clave, datos)
        if fila.secuencia in procesados:
            if procesados[fila.secuencia] != evento:
                raise ValueError("Versiones contradictorias")
            continue
        if (fila.op == "I" and clave in activos) or (
            fila.op in ("U", "D") and clave not in activos
        ):
            raise ValueError("Transición inválida")
        if fila.op == "D":
            if activos[clave] != datos:
                raise ValueError("La imagen previa no coincide")
            del activos[clave]
        elif fila.op in ("I", "U"):
            activos[clave] = datos
        else:
            raise ValueError("Operación desconocida")
        procesados[fila.secuencia] = evento
    return activos, procesados


assert l.id_ticket.is_unique
inicial = {
    v[0]: tuple(v[1:]) for v in l[["id_ticket"] + campos].itertuples(index=False, name=None)
}
estado = inicial
vistos = {}


def tabla(d):
    return (
        pd.DataFrame.from_dict(d, orient="index", columns=campos)
        .rename_axis("id_ticket")
        .sort_index()
    )


for n, lote in c.groupby("lote", sort=True):
    estado, vistos = cargar(estado, vistos, lote)
    assert cargar(estado, vistos, lote) == (estado, vistos)
t = tabla(estado).reset_index()

t["perdida"] = (t.costo - t.importe).clip(lower=0)
locales = t.groupby("id_local").agg(tickets=("id_ticket", "size"), perdida=("perdida", "sum"))


def elegir(limite):
    candidatos = []
    for a, b in combinations(sorted(locales.index), 2):
        tickets, perdida = locales.loc[[a, b], ["tickets", "perdida"]].sum().tolist()
        if tickets <= limite:
            candidatos.append((limite, a, b, tickets, perdida))
    return min(candidatos, key=lambda x: (-x[4], x[3], x[1], x[2]), default=None)


assert elegir(350) is None
out = pd.DataFrame(
    [elegir(n) for n in [400, 420, 450]],
    columns=["limite", "local_a", "local_b", "tickets", "perdida"],
)
print(out.to_csv(index=False), end="")
