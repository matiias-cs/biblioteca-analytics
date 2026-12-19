"""Laboratorio local del grupo 11. No se conecta a Azure ni escribe en los CSV."""

import argparse
import csv
import sqlite3
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
FUENTE = BASE.parents[1] / "datos" / "csv_11"
CAMPOS = ["id_retorno", "id_giro", "dia_regreso", "aptas", "rotas"]
CASOS = ("correcto", "ausente", "corto", "duplicado", "intercambio", "interrupcion", "carpeta")


def leer(ruta, campos=None):
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        if campos and lector.fieldnames != campos:
            raise ValueError("Encabezado distinto del contrato")
        return list(lector)


def conectar():
    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE etapa (
      corrida TEXT, semana INTEGER CHECK(semana BETWEEN 1 AND 4),
      id_retorno INTEGER,id_giro INTEGER,dia_regreso INTEGER CHECK(dia_regreso BETWEEN 1 AND 28),
      aptas INTEGER CHECK(aptas>=0),rotas INTEGER CHECK(rotas>=0),
      CHECK(semana=(dia_regreso-1)/7+1), CHECK(aptas+rotas>0),PRIMARY KEY(corrida,id_retorno));
    CREATE TABLE actual (unico INTEGER PRIMARY KEY CHECK(unico=1), corrida TEXT);
    INSERT INTO actual VALUES(1,NULL);
    """)
    return db


def preparar(n, carpeta, caso):
    if carpeta != f"semana={n:02}":
        raise ValueError("Carpeta no prevista")
    if caso == "ausente" and n == 2:
        raise FileNotFoundError("Falta la carpeta de la semana 2")
    datos = leer(BASE / "entrada" / carpeta / "retornos.csv", CAMPOS)
    filas = [[int(x[k]) for k in CAMPOS] for x in datos]
    if caso == "corto" and n == 3:
        filas = [f for f in filas if f[0] != 189]
    if caso == "duplicado" and n == 4:
        filas.append(filas[0].copy())
    if caso == "intercambio" and n == 3:
        mapa = {f[0]: f for f in filas}
        mapa[189][1], mapa[222][1] = mapa[222][1], mapa[189][1]
    return filas


def cargar(db, run, caso):
    control = leer(FUENTE / "control_lago.csv")
    if sorted(int(r["semana"]) for r in control) != [1, 2, 3, 4]:
        raise ValueError("Catálogo inválido")
    for c in control:
        n = int(c["semana"])
        filas = preparar(n, c["carpeta"], caso)
        # Una copia que termina puede seguir estando incompleta.
        with db:
            semana = 1 if n == 2 and caso == "carpeta" else n
            db.executemany(
                "INSERT INTO etapa VALUES(?,?,?,?,?,?,?)",
                [(run, semana, *fila) for fila in filas],
            )
    with db:
        for c in control:
            encontrado = db.execute(
                "SELECT COUNT(*),SUM(aptas),SUM(rotas) FROM etapa WHERE corrida=? AND semana=?",
                (run, int(c["semana"])),
            ).fetchone()
            esperado = tuple(int(c[k]) for k in ("filas", "aptas", "rotas"))
            if encontrado != esperado:
                raise ValueError(
                    f"Semana {c['semana']}, recibido {encontrado}, esperado {esperado}"
                )
        referencia = {
            tuple(int(r[k]) for k in CAMPOS) for r in leer(FUENTE / "retornos.csv", CAMPOS)
        }
        detalle = set(
            db.execute(
                "SELECT id_retorno,id_giro,dia_regreso,aptas,rotas FROM etapa WHERE corrida=?",
                (run,),
            )
        )
        if detalle != referencia:
            raise ValueError(
                "Diferencias en retornos " + str(sorted({t[0] for t in detalle ^ referencia}))
            )
        db.execute("UPDATE actual SET corrida=? WHERE unico=1", (run,))
        if caso == "interrupcion":
            raise RuntimeError("Fallo simulado antes de confirmar")


def ver(db):
    return db.execute("""SELECT semana,COUNT(*),SUM(aptas),SUM(rotas),SUM(aptas+rotas)
      FROM etapa JOIN actual USING(corrida) GROUP BY semana ORDER BY semana""").fetchall()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--caso", choices=(*CASOS, "todos"), default="todos")
    args = parser.parse_args()
    db = conectar()
    try:
        cargar(db, "inicial", "correcto")
        base = ver(db)
        for caso in CASOS if args.caso == "todos" else [args.caso]:
            anterior = db.execute("SELECT corrida FROM actual").fetchone()[0]
            try:
                cargar(db, caso, caso)
            except (
                ValueError,
                FileNotFoundError,
                sqlite3.IntegrityError,
                RuntimeError,
            ) as exc:
                if caso == "correcto":
                    raise
                resultado = f"Retenido. {exc}"
            else:
                if caso != "correcto":
                    raise AssertionError(f"Se publicó el fallo {caso}")
                resultado = "Publicado"
            visible = db.execute("SELECT corrida FROM actual").fetchone()[0]
            if visible != (caso if caso == "correcto" else anterior) or ver(db) != base:
                raise AssertionError("Versión visible incorrecta")
            print(f"{caso} | {resultado} | Visible {visible}", file=sys.stderr)
        w = csv.writer(sys.stdout, lineterminator="\n")
        w.writerow(["semana", "filas", "aptas", "rotas", "unidades"])
        w.writerows(ver(db))
    finally:
        db.close()


if __name__ == "__main__":
    main()
