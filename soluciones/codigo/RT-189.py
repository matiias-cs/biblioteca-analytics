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


def resumen(n, d):
    t = tabla(d)
    return [n, len(t), t.importe.sum(), t.costo.sum(), (t.importe - t.costo).sum()]


res = [resumen(0, estado)]
for n, lote in c.groupby("lote", sort=True):
    estado, vistos = cargar(estado, vistos, lote)
    assert cargar(estado, vistos, lote) == (estado, vistos)
    res.append(resumen(n, estado))
print(
    pd.DataFrame(res, columns=["lote", "activos", "importe", "costo", "aporte"]).to_csv(
        index=False
    ),
    end="",
)
