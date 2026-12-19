import sqlite3

from comun_10 import leer, portico

t, v, _ = portico()


# El adaptador detiene la carga ante claves repetidas. Nunca publica un día ambiguo.
control = (
    t.assign(mal=t.reglas.gt(0))
    .groupby(["dia", "formato"])
    .agg(leidas=("folio", "size"), total=("centimos", "sum"), rechazos=("mal", "sum"))
    .reset_index()
)
log = leer("remesas").merge(
    control, how="outer", on=["dia", "formato"], validate="one_to_one", indicator=True
)
if log._merge.eq("right_only").any():
    raise ValueError("Día no previsto")
log["aceptada"] = (
    (log.leidas == log.filas)
    & (log.total == log.total_cent)
    & (100 * log.rechazos <= 5 * log.filas)
).astype(int)
db = sqlite3.connect(":memory:")
log.drop(columns="_merge").to_sql("control", db, index=False)
v[["id_sede", "dia", "formato", "cobro", "uso"]].to_sql("validas", db, index=False)
db.execute(
    "CREATE TABLE mart (id_sede INT,dia INT,validas INT,bloques INT,cobro INT,PRIMARY KEY(id_sede,dia))"
)


def publicar(fallar=False):
    with db:
        db.execute("DELETE FROM mart")
        db.execute("""INSERT INTO mart
        SELECT v.id_sede,v.dia,COUNT(*),SUM(v.uso),SUM(v.cobro)
        FROM validas v JOIN control c ON c.dia=v.dia AND c.formato=v.formato
        WHERE c.aceptada=1 GROUP BY v.id_sede,v.dia""")
        if fallar:
            db.execute("DELETE FROM mart")
            raise RuntimeError("Simulación de interrupción")


def estado():
    return db.execute("SELECT * FROM mart ORDER BY id_sede,dia").fetchall()


publicar()
antes = estado()
assert len(antes) == 104
publicar()
assert estado() == antes
try:
    publicar(True)
except RuntimeError:
    assert estado() == antes
print("id_sede,validas,bloques,cobro")
for fila in db.execute(
    "SELECT id_sede,SUM(validas),SUM(bloques),SUM(cobro) FROM mart GROUP BY id_sede ORDER BY id_sede"
):
    print(*fila, sep=",")
db.close()
