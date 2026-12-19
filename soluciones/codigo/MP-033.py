import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_09"


def leer(nombre):
    return pd.read_csv(base / (nombre + ".csv"))


l = leer("lavados")
c = leer("cambios")
z = leer("zonas")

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


def armar(recibos, dimension):
    if not dimension.id_version.is_unique:
        raise ValueError("Versión duplicada")
    for local in range(1, 10):
        intervalos = dimension[dimension.id_local == local]
        for dia in range(1, 31):
            if ((intervalos.inicia <= dia) & (dia < intervalos.fin_excl)).sum() != 1:
                raise ValueError("Vigencia incorrecta")
    estado, vistos = inicial, {}
    for n, entradas in recibos.groupby("lote", sort=True):
        estado, vistos = cargar(estado, vistos, entradas)
    t = (
        pd.DataFrame.from_dict(estado, orient="index", columns=campos)
        .rename_axis("id_ticket")
        .reset_index()
    )
    cruce = t.merge(dimension, on="id_local").query("inicia<=dia_servicio<fin_excl")
    if not cruce.id_ticket.is_unique or len(cruce) != len(t):
        raise ValueError("Cobertura del hecho")
    return (
        cruce[["id_ticket", "id_version", "dia_servicio", "canal", "importe", "costo"]]
        .sort_values("id_ticket")
        .reset_index(drop=True)
    )


# Las pruebas se completan antes de abrir el destino de consumo.
hecho = armar(c, z)
pd.testing.assert_frame_equal(hecho, armar(pd.concat([c, c[c.lote == 4]]), z))
conflicto = c.copy()
conflicto.loc[conflicto.id_fila == 1207, "importe"] += 1
hueco = z.copy()
hueco.loc[hueco.id_version == 2, "inicia"] += 1
solape = z.copy()
solape.loc[solape.id_version == 2, "inicia"] -= 1
for tabla, dim in [(conflicto, z), (c, hueco), (c, solape)]:
    try:
        armar(tabla, dim)
    except ValueError:
        continue
    raise AssertionError("Se aceptó una versión defectuosa")
with TemporaryDirectory() as d:
    db = sqlite3.connect(Path(d) / "espuma.db")
    try:
        db.execute("PRAGMA foreign_keys=ON")
        l.to_sql("foto_inicial", db, index=False)
        c.to_sql("recepcion", db, index=False)
        z.to_sql("dim_local", db, index=False)
        db.execute("CREATE UNIQUE INDEX por_version ON dim_local(id_version)")
        db.execute(
            "CREATE TABLE hecho(id_ticket INTEGER PRIMARY KEY,id_version INTEGER NOT NULL REFERENCES dim_local(id_version),dia_servicio INTEGER,canal TEXT,importe INTEGER,costo INTEGER)"
        )
        hecho.to_sql("hecho", db, index=False, if_exists="append")
        db.execute("""CREATE TABLE mart AS
            SELECT d.zona || '-' || h.canal AS clave, COUNT(*) AS tickets,
                   SUM(importe) AS importe, SUM(importe-costo) AS aporte
            FROM hecho h JOIN dim_local d USING(id_version)
            GROUP BY d.zona,h.canal""")
        assert db.execute(
            "SELECT zona,importe-costo FROM hecho JOIN dim_local USING(id_version) WHERE id_ticket=1"
        ).fetchone() == ("Sur", 20)
        assert db.execute(
            "SELECT SUM(tickets),SUM(importe),SUM(aporte) FROM mart"
        ).fetchone() == (1860, 63162, 19495)
        db.commit()
        print(
            pd.read_sql_query("SELECT * FROM mart ORDER BY clave", db).to_csv(index=False),
            end="",
        )
    finally:
        db.close()
