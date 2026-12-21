import json
import sys
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "laboratorio" / "16"))
from api_local import laboratorio

with laboratorio() as url:
    destino = url
    filas = []
    for _ in range(2):
        with urlopen(destino, timeout=4) as res:
            pagina = json.load(res)
            print(res.status, res.headers["Content-Type"], pagina["total"])
        claves = [x["evento"] for x in pagina["items"]]
        filas.append((pagina["pagina"], len(claves), min(claves), max(claves)))
        destino = url + "?" + urlencode({"cursor": pagina["siguiente"]})
    try:
        with urlopen(url + "?cursor=no-existe", timeout=4):
            raise AssertionError("El servidor aceptó un cursor inválido")
    except HTTPError as error:
        print("Cursor inválido", error.code)
        error.close()
        assert error.code == 400
print("pagina,filas,inicio,fin")
for fila in filas:
    print(*fila, sep=",")
