"""Funciones comunes de referencia para Pórtico y Brote. Solo leen los CSV originales."""

from collections import defaultdict
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parents[2] / "datos" / "csv_10"


def leer(tabla):
    return pd.read_csv(BASE / (tabla + ".csv"))


def adaptar(tabla, version):
    comun = [
        "formato",
        "folio",
        "dia",
        "id_sede",
        "inicio",
        "duracion",
        "centimos",
        "estado",
        "canal",
    ]
    if version == 1:
        m = {"folio", "dia", "id_sede", "desde_min", "minutos", "soles", "estado"}
    elif version == 2:
        m = {
            "codigo",
            "dia",
            "oficina",
            "inicio_bloque",
            "bloques",
            "centimos",
            "situacion",
            "canal",
        }
    else:
        raise ValueError("Formato desconocido")
    if not tabla.columns.is_unique or not m.issubset(tabla.columns):
        raise ValueError("Esquema incompatible")
    tabla = tabla.copy()
    if tabla[list(m)].isna().any().any():
        raise ValueError("Campo obligatorio vacío")
    numericas = m - {"estado", "situacion", "canal"}
    if not all(pd.api.types.is_integer_dtype(tabla[c]) for c in numericas):
        raise ValueError("Se esperaban enteros")
    if version == 1:
        if tabla[["desde_min", "minutos"]].mod(30).ne(0).any().any():
            raise ValueError("Minutos fuera de la cuadrícula")
        tabla = tabla.assign(
            inicio=tabla.desde_min // 30,
            duracion=tabla.minutos // 30,
            centimos=100 * tabla.soles,
            canal="SinDato",
        )
    else:
        tabla = tabla.assign(
            folio=tabla.codigo,
            id_sede=tabla.oficina,
            inicio=tabla.inicio_bloque,
            duracion=tabla.bloques,
            estado=tabla.situacion.map({"OK": "Usada", "X": "Anulada", "F": "Ausente"}).fillna(
                "Desconocido"
            ),
        )
    tabla["formato"] = version
    if (
        tabla.folio.duplicated().any()
        or not tabla.dia.between(14 * (version - 1) + 1, 14 * version).all()
    ):
        raise ValueError("Clave duplicada o fecha inesperada")
    return tabla[comun]


def portico():
    t = pd.concat(
        [adaptar(leer("agenda_v1"), 1), adaptar(leer("agenda_v2"), 2)], ignore_index=True
    )
    sedes = leer("espacios")
    assert sedes.id_sede.is_unique
    t["sede_mal"] = ~t.id_sede.isin(sedes.id_sede)
    t["estado_mal"] = ~t.estado.isin(["Usada", "Anulada", "Ausente"])
    t["tiempo_mal"] = (t.inicio < 0) | (t.duracion <= 0) | (t.inicio + t.duracion > 16)
    t["monto_mal"] = t.centimos <= 0
    t["reglas"] = t[["sede_mal", "estado_mal", "tiempo_mal", "monto_mal"]].sum(axis=1)
    v = t[t.reglas == 0].copy()
    assert v.centimos.mod(2).eq(0).all()
    v["cobro"] = v.centimos * v.estado.map({"Usada": 2, "Ausente": 1, "Anulada": 0}) // 2
    v["uso"] = v.duracion * v.estado.eq("Usada")
    return t, v, sedes


def simular(modo="FEFO", ampliar=0, extra=None):
    """Reconstruye las 112 filas sin consultar las salidas observadas."""
    if modo not in ("FEFO", "FIFO"):
        raise ValueError("Usa FEFO o FIFO")
    entradas = defaultdict(list)
    for fila in leer("partidas_flor").itertuples(index=False):
        entradas[(fila.flor, fila.llegada_dia)].append(
            [fila.vence + ampliar, fila.llegada_dia, fila.lote_flor, fila.unidades]
        )
    if extra is not None:
        flor, dia = extra
        entradas[(flor, dia)].append([dia + 2, dia, 999, 12])
    demanda = leer("pedidos_flor")[["flor", "dia", "solicitados"]].sort_values(["flor", "dia"])
    salida = []
    for flor, serie in demanda.groupby("flor"):
        inventario = []
        for fila in serie.itertuples(index=False):
            dia = fila.dia
            inventario.extend(entradas[flor, dia])
            criterio = 0 if modo == "FEFO" else 1
            inventario.sort(key=lambda lote: (lote[criterio], lote[2]))
            pendiente = fila.solicitados
            for lote in inventario:
                venta = min(pendiente, lote[3])
                lote[3] -= venta
                pendiente -= venta
                if pendiente == 0:
                    break
            merma = sum(lote[3] for lote in inventario if lote[0] == dia)
            inventario = [lote for lote in inventario if lote[3] > 0 and lote[0] > dia]
            saldo = sum(lote[3] for lote in inventario)
            salida.append(
                [flor, dia, fila.solicitados, fila.solicitados - pendiente, merma, saldo]
            )
    return pd.DataFrame(
        salida, columns=["flor", "dia", "solicitados", "vendidos", "merma", "saldo"]
    )


def indicadores(tabla):
    t = tabla.merge(leer("ramos"), on="flor", how="left", validate="many_to_one")
    t["aporte"] = t.vendidos * (t.precio - t.costo) - t.merma * t.costo
    t["cierre"] = t.saldo * t.dia.eq(28)
    return t.groupby("flor")[["vendidos", "merma", "cierre", "aporte"]].sum()
