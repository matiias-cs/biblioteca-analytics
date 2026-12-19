from comun_10 import leer, portico

t, _, _ = portico()


def bloquear(malos, total):
    return 100 * malos > 5 * total


assert not bloquear(5, 100) and bloquear(6, 100)
u = (
    t.assign(mal=t.reglas.gt(0))
    .groupby(["dia", "formato"])
    .agg(leidas=("folio", "size"), monto=("centimos", "sum"), rechazos=("mal", "sum"))
)
h = leer("remesas").merge(
    u.reset_index(), on=["dia", "formato"], how="outer", validate="one_to_one", indicator=True
)
if h._merge.eq("right_only").any():
    raise ValueError("Día inesperado")
h["bloqueo"] = (
    (h.leidas != h.filas) | (h.total_cent != h.monto) | bloquear(h.rechazos, h.filas)
).astype(int)
h["publicables"] = (h.leidas - h.rechazos).where(h.bloqueo == 0, 0).astype(int)
print(
    h.sort_values("dia")[["dia", "filas", "rechazos", "bloqueo", "publicables"]].to_csv(
        index=False
    ),
    end="",
)
