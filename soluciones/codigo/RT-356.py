import json
from urllib.parse import urlencode
from urllib.request import urlopen

from repara16 import CAMPOS, ENTEROS, laboratorio

print("escenario,paginas,recibido,publicado")
for modo in ("ciclo", "esquema", "hueco"):
    vistos = set()
    recibidos = []
    cursor = None
    publicado = 0
    with laboratorio(modo) as url:
        while cursor not in vistos and len(vistos) < 25:
            vistos.add(cursor)
            with urlopen(
                url + ("?" + urlencode({"cursor": cursor}) if cursor else ""), timeout=4
            ) as res:
                pagina = json.load(res)
            recibidos.extend(pagina["items"])
            if any(
                set(f) != set(CAMPOS)
                or any(type(f[c]) is not (int if c in ENTEROS else str) for c in CAMPOS)
                for f in pagina["items"]
            ):
                break
            cursor = pagina["siguiente"]
            if cursor is None:
                esperados = set(range(1, pagina["total"] + 1))
                faltantes = esperados - {f["evento"] for f in recibidos}
                publicado = int(not faltantes and len(esperados) == len(recibidos))
                assert faltantes == {240}
                break
    print(modo, len(vistos), len(recibidos), publicado, sep=",")
