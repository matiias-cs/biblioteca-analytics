from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_18"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


personas = leer("personas_tr")
pedidos = leer("pedidos_tr")

canales = leer("canales_tr")


def preparar(personas, pedidos, canales):
    # Las claves de los padres deben existir antes de combinar.
    if not (
        personas.persona.is_unique
        and pedidos.pedido_tr.is_unique
        and canales.canal_tr.is_unique
    ):
        raise ValueError("Clave duplicada")
    if (
        not pedidos.persona.isin(personas.persona).all()
        or not personas.canal_tr.isin(canales.canal_tr).all()
    ):
        raise ValueError("Referencia ausente")
    if (
        not pedidos.dia.between(1, 14).all()
        or (pedidos[["bruto_cent", "costo_cent", "canje_cent"]] < 0).any().any()
    ):
        raise ValueError("Rango inválido")
    if (
        not pedidos.canje_cent.isin([0, 600]).all()
        or (pedidos.canje_cent > pedidos.bruto_cent).any()
    ):
        raise ValueError("Importe inválido")
    x = personas.merge(canales, on="canal_tr", validate="m:1")
    o = pedidos.sort_values(["persona", "dia", "pedido_tr"]).merge(
        x, on="persona", validate="m:1"
    )
    no_vale = o.recibido.ne(1) | o.brazo.ne("Cupon") | o.duplicated("persona")
    if (no_vale & o.canje_cent.gt(0)).any():
        raise ValueError("Canje no autorizado")
    o["venta"] = o.bruto_cent - o.canje_cent
    o["margen"] = o.venta - o.costo_cent
    g = o.groupby("persona").agg(
        pedidos=("pedido_tr", "size"),
        venta=("venta", "sum"),
        canje=("canje_cent", "sum"),
        margen=("margen", "sum"),
    )
    x = x.merge(g, on="persona", how="left", validate="1:1")
    for col in g.columns:
        x[col] = x[col].fillna(0).astype(int)
    x["contacto"] = x.contacto_cent.where(x.brazo.eq("Cupon"), 0)
    x["aporte"] = x.margen - x.contacto
    x["compran"] = x.pedidos.gt(0).astype(int)
    x["grupo"] = x.canal_tr + x.brazo
    x["asignados"] = 1
    assert len(x) == len(personas) and x.pedidos.sum() == len(pedidos)
    return x.sort_values("persona").reset_index(drop=True)


datos = preparar(personas, pedidos, canales)

pd.testing.assert_frame_equal(
    datos,
    preparar(personas.sample(frac=1, random_state=5), pedidos.iloc[::-1], canales),
)


def rechazar(p, o, motivo):
    try:
        preparar(p, o, canales)
    except ValueError as exc:
        assert str(exc) == motivo
    else:
        raise AssertionError(motivo)


rechazar(personas, pd.concat([pedidos, pedidos.head(1)]), "Clave duplicada")
copia = personas.copy()
copia.loc[copia.persona == 13, "recibido"] = 0
rechazar(copia, pedidos, "Canje no autorizado")
extrano = pedidos.copy()
extrano.iloc[0, extrano.columns.get_loc("persona")] = 9000
rechazar(personas, extrano, "Referencia ausente")


def resumir(tabla):
    return tabla.groupby("grupo")[
        ["asignados", "compran", "pedidos", "venta", "contacto", "aporte"]
    ].sum()


print(resumir(datos).to_csv(), end="")
