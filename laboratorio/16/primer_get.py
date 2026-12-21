"""Punto de partida. El servidor temporal se apaga incluso si tu código falla."""

import json
from urllib.request import urlopen

from api_local import laboratorio

with laboratorio("normal") as url:
    with urlopen(url, timeout=4) as respuesta:
        pagina = json.load(respuesta)
        print(respuesta.status, respuesta.headers["Content-Type"])
    print("Campos", list(pagina))
    print("Primera lectura", pagina["items"][0])
    # Escribe aquí la petición siguiente usando el cursor recibido.
