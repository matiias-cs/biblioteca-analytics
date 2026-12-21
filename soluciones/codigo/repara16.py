"""Funciones de referencia de Repara. Desde soluciones/codigo/ o los scripts de la entrega 16."""

import csv
import json
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen

RAIZ = Path(__file__).resolve().parents[2]
BASE = RAIZ / "datos" / "csv_16"
sys.path.insert(0, str(RAIZ / "laboratorio" / "16"))
from api_local import CASOS, laboratorio

__all__ = [
    "CAMPOS",
    "CASOS",
    "ENTEROS",
    "VENTA",
    "descargar",
    "extraer",
    "fecha",
    "laboratorio",
    "leer",
    "transformar",
]

CAMPOS = [
    "evento",
    "lote",
    "orden",
    "rev",
    "sede_txt",
    "tipo_txt",
    "dia_txt",
    "min_txt",
    "estado_rp",
]
ENTEROS = CAMPOS[:4]
VENTA = [
    "orden",
    "dia_serv",
    "semana",
    "id_sucursal",
    "id_servicio",
    "id_tarifa",
    "minutos",
    "bruto_cent",
    "coste_cent",
    "en_plazo",
]


def leer(nombre):
    with (BASE / f"{nombre}_rp.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def descargar(url, bitacora):
    cursor = None
    vistos = set()
    filas = []
    total = None
    while True:
        if cursor in vistos or len(vistos) >= 25:
            raise ValueError("Ciclo o límite de páginas")
        vistos.add(cursor)
        destino = url + (
            "?" + urlencode({"cursor": cursor}) if cursor is not None else ""
        )
        for intento in (1, 2, 3):
            try:
                with urlopen(destino, timeout=4) as res:
                    bitacora.append((len(vistos), intento, res.status))
                    pagina = json.load(res)
                break
            except HTTPError as error:
                bitacora.append((len(vistos), intento, error.code))
                error.close()
                if error.code not in (429, 503) or intento >= 3:
                    raise
                espera = int(error.headers.get("Retry-After", intento))
                if not 0 <= espera <= 5:
                    raise ValueError(
                        "Espera superior al límite de la práctica"
                    ) from error
                time.sleep(espera)
        if pagina["pagina"] != len(vistos) or not isinstance(pagina["items"], list):
            raise ValueError("Página inesperada")
        if total is None:
            total = pagina["total"]
        if total != 600 or total != pagina["total"]:
            raise ValueError("Manifiesto incompatible")
        for fila in pagina["items"]:
            if set(fila) != set(CAMPOS) or any(
                type(fila[c]) is not (int if c in ENTEROS else str) for c in CAMPOS
            ):
                raise ValueError(f"Contrato incompatible en página {len(vistos)}")
        filas.extend(pagina["items"])
        cursor = pagina["siguiente"]
        if cursor is None:
            break
        if not isinstance(cursor, str) or not cursor:
            raise ValueError("Cursor incorrecto")
    if [f["evento"] for f in filas] != list(range(1, total + 1)):
        raise ValueError("Faltan eventos o hay repeticiones fuera del contrato")
    return filas


def extraer(escenario="normal", bitacora=None):
    with laboratorio(escenario) as url:
        return descargar(url, [] if bitacora is None else bitacora)


def fecha(texto):
    for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
        try:
            d = datetime.strptime(texto, fmt).date()
        except ValueError:
            continue
        if d.strftime(fmt) == texto and (d.year, d.month) == (2026, 5) and d.day <= 28:
            return d.day
    return None


def transformar(capturas):
    sedes = {x["local_rp"]: int(x["id_sucursal"]) for x in leer("sedes")}
    alias = {x["clave_rp"]: int(x["id_servicio"]) for x in leer("alias")}
    tarifas = [{k: int(v) for k, v in x.items()} for x in leer("precios")]
    costes = {}
    for p in leer("piezas"):
        orden = int(p["orden"])
        costes[orden] = costes.get(orden, 0) + int(p["pieza_cent"])
    vigentes = {}
    versiones = {}
    for f in capturas:
        orden = f["orden"]
        clave = (orden, f["rev"])
        contenido = tuple(f[c] for c in CAMPOS[4:])
        if clave in versiones and versiones[clave] != contenido:
            raise ValueError(f"Dos contenidos para {clave}")
        versiones[clave] = contenido
        if orden not in vigentes or (f["rev"], f["evento"]) > (
            vigentes[orden]["rev"],
            vigentes[orden]["evento"],
        ):
            vigentes[orden] = f
    partes = []
    descartes = []
    for orden, f in sorted(vigentes.items()):
        sede = sedes.get(f["sede_txt"].strip().upper())
        tipo = alias.get(f["tipo_txt"].strip().upper())
        dia = fecha(f["dia_txt"])
        try:
            minutos = int(f["min_txt"])
        except ValueError:
            minutos = None
        motivos = [
            nombre
            for nombre, error in [
                ("anulada", f["estado_rp"] == "ANULADA"),
                ("sede", sede is None),
                ("servicio", tipo is None),
                ("fecha", dia is None),
                ("tiempo", minutos is None or not 1 <= minutos <= 600),
            ]
            if error
        ]
        if motivos:
            descartes.append(
                {
                    "orden": orden,
                    "evento": f["evento"],
                    "motivo": motivos[0],
                    "fallos": len(motivos),
                }
            )
            continue
        tarifa = [
            p
            for p in tarifas
            if p["id_servicio"] == tipo and p["desde_dia"] <= dia <= p["hasta_dia"]
        ]
        if len(tarifa) != 1:
            raise ValueError(f"Tarifa no unívoca en orden {orden}")
        precio = tarifa[0]
        partes.append(
            dict(
                zip(
                    VENTA,
                    [
                        orden,
                        dia,
                        (dia - 1) // 7 + 1,
                        sede,
                        tipo,
                        precio["id_tarifa"],
                        minutos,
                        precio["tarifa_cent"],
                        costes.get(orden, 0),
                        int(minutos <= precio["meta_min"]),
                    ],
                )
            )
        )
    return partes, descartes
