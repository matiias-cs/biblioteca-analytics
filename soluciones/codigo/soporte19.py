"""Lectores y cálculos compartidos para reproducir las soluciones del cierre."""

from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parents[2] / "datos" / "csv_19"


def leer(nombre):
    return pd.read_csv(BASE / (nombre + ".csv"))


def clasificar(remesas, facturas):
    """Cada fila recibe un único destino. La anulación más reciente prevalece."""
    x = remesas.sort_values(
        ["abono", "revision_da", "fila_da"], ascending=[True, False, True]
    ).copy()
    assert x.fila_da.is_unique
    assert (
        x.groupby(["abono", "revision_da"])[["dia", "doc", "monto", "vigente"]]
        .nunique()
        .le(1)
        .all()
        .all()
    )
    x["motivo"] = 0
    # Se sobrescribe de menor a mayor prioridad.
    x.loc[x.vigente.eq(0), "motivo"] = 3
    x.loc[x.duplicated("abono"), "motivo"] = 2
    x.loc[x.duplicated(["abono", "revision_da"]), "motivo"] = 1
    x.loc[x.monto.le(0), "motivo"] = 5
    x.loc[~x.doc.isin(facturas.doc), "motivo"] = 4
    return x


def cartera(dia=90):
    """Una fila por documento emitido. Los pagos ya están depurados."""
    f = leer("facturas_da")
    p = leer("pagos_da")
    validos = (
        p[p.dia <= dia]
        .groupby("doc", as_index=False)
        .agg(cobrado=("monto", "sum"), abonos=("abono", "size"), ultimo=("dia", "max"))
    )
    x = (
        f[f.emision <= dia]
        .merge(validos, how="left", on="doc", validate="1:1")
        .merge(leer("socios_da"), on="socio", validate="m:1")
    )
    for k in ("cobrado", "abonos", "ultimo"):
        x[k] = x[k].fillna(0).astype(int)
    x["saldo"] = x.importe - x.cobrado
    assert (x.saldo >= 0).all() and len(x) == (f.emision <= dia).sum()
    x["edad"] = (dia - x.vence).clip(lower=0)
    x["vencido"] = x.saldo.where(x.edad > 0, 0)
    x["exigible"] = x.vencido.where(x.disputa == 0, 0)
    return x


def clientes(dia=90):
    x = cartera(dia)
    totales = x.groupby("socio").agg(
        documentos=("doc", "size"),
        facturado=("importe", "sum"),
        saldo=("saldo", "sum"),
        vencido=("vencido", "sum"),
        exigible=("exigible", "sum"),
    )
    y = (
        leer("socios_da")
        .merge(totales, how="left", on="socio", validate="1:1")
        .fillna(0)
        .astype(int)
    )
    y["exceso"] = (y.saldo - y.limite).clip(lower=0)
    return y


def mensual():
    """Puente de ingresos. Las bajas y contracciones se expresan en positivo."""
    m = (
        leer("meses_co")
        .merge(leer("cuentas_co"), on="cuenta", validate="m:1")
        .sort_values(["cuenta", "mes"])
    )
    assert not m.duplicated(["cuenta", "mes"]).any()
    assert (
        m.groupby("cuenta").size()
        == (9 - leer("cuentas_co").set_index("cuenta").sort_index().alta)
    ).all()
    m["edad"] = m.mes - m.alta
    m["mrr"] = m.plazas * 30
    m["coste"] = m.plazas * 8 + m.consultas * 6
    m["margen"] = m.mrr - m.coste
    m["antes"] = m.groupby("cuenta").mrr.shift(fill_value=0)
    m["nueva"] = m.mrr.where(m.edad == 0, 0)
    m["retorno"] = m.mrr.where((m.edad > 0) & (m.antes == 0), 0)
    m["sube"] = (m.mrr - m.antes).clip(lower=0).where(m.antes > 0, 0)
    m["baja"] = m.antes.where(m.mrr == 0, 0)
    m["reduce"] = (m.antes - m.mrr).clip(lower=0).where(m.mrr > 0, 0)
    m["retenido"] = m.antes - m.baja - m.reduce
    assert (m.retenido + m.sube + m.nueva + m.retorno == m.mrr).all()
    return m


def cocina():
    x = (
        leer("cocina_ba")
        .merge(leer("platos_ba"), on="plato", validate="m:1")
        .merge(leer("locales_ba"), on="local_ba", validate="m:1")
    )
    assert len(x) == 560 and not x.duplicated(["local_ba", "plato", "dia"]).any()
    x["semana"] = (x.dia - 1) // 7 + 1
    x["servidas"] = x[["demanda", "hechas"]].min(axis=1)
    x["faltan"] = x.demanda - x.servidas
    x["sobran"] = x.hechas - x.servidas
    x["netas"] = x.servidas - x.devueltas
    x["tarifa"] = x.precio - 2 * x.oferta
    x["venta"] = x.netas * x.tarifa
    x["aporte"] = x.venta + x.sobran * x.rescate - x.hechas * x.coste
    return x


def jornadas():
    x = cocina()
    j = x.groupby(["local_ba", "dia"], as_index=False)[
        [
            "demanda",
            "hechas",
            "servidas",
            "faltan",
            "sobran",
            "netas",
            "venta",
            "aporte",
        ]
    ].sum()
    j = j.merge(leer("locales_ba"), how="left", on="local_ba", validate="m:1")
    j["resultado"] = j.aporte - j.fijo
    j["exceso"] = (j.hechas - j.cupo).clip(lower=0)
    return j
