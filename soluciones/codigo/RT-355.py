from urllib.error import HTTPError

from repara16 import extraer

print("escenario,peticiones,aceptadas,publicado")
for modo in ("normal", "pausa", "ocupado"):
    log = []
    try:
        datos = extraer(modo, log)
        listo = int(len(datos) == 600)
    except HTTPError as exc:
        if exc.code != 503:
            raise
        listo = 0
    print(modo, len(log), sum(estado == 200 for _, _, estado in log), listo, sep=",")
