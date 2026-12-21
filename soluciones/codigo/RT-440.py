"""Inicia primero python azure/19/api.py desde la raíz."""

import json
import time
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

import pandas as pd
from soporte19 import clasificar, leer


def pagina(cursor):
    for intento in range(3):
        try:
            with urlopen(
                f"http://127.0.0.1:8819/remesas?cursor={cursor}", timeout=4
            ) as r:
                return json.load(r)
        except HTTPError as exc:
            if exc.code < 500 or intento == 2:
                raise
        except (URLError, TimeoutError):
            if intento == 2:
                raise
        time.sleep(2**intento)


def extraer(repetir):
    recibidas = {}
    cursor = 0
    repetido = False
    while cursor is not None:
        respuesta = pagina(cursor)
        for fila in respuesta["filas"]:
            clave = fila["fila_da"]
            if clave in recibidas and recibidas[clave] != fila:
                raise ValueError("Misma fila física con distinto contenido")
            recibidas[clave] = fila
        if repetir and cursor == 150 and not repetido:
            repetido = True
            continue
        nuevo = respuesta["siguiente"]
        if nuevo is not None and nuevo <= cursor:
            raise ValueError("Cursor estancado")
        cursor = nuevo
    return (
        pd.DataFrame(recibidas.values()).sort_values("fila_da").reset_index(drop=True)
    )


if __name__ == "__main__":
    x = extraer(True)
    pd.testing.assert_frame_equal(x, extraer(False))
    assert len(x) == 729
    x = clasificar(x, leer("facturas_da"))
    x["lote"] = (x.fila_da - 1) // 150 + 1
    resumen = (
        x[x.motivo == 0]
        .groupby("lote")
        .agg(aceptados=("abono", "size"), importe=("monto", "sum"))
    )
    print(resumen.to_csv(), end="")
