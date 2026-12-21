"""API de lectura de remesas para RT-440. Solo escucha en la interfaz local."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit

from simular import originales

datos = originales()
columnas = ["fila_da", "abono", "revision_da", "doc", "dia", "monto", "vigente"]


class Api(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/remesas":
            self.send_error(404)
            return
        try:
            cursor = int(parse_qs(url.query).get("cursor", ["0"])[0])
        except ValueError:
            cursor = -1
        if cursor not in range(0, len(datos), 150):
            self.send_error(400, "Cursor no valido")
            return
        fin = cursor + 150
        cuerpo = json.dumps(
            {
                "filas": [dict(zip(columnas, f)) for f in datos[cursor:fin]],
                "siguiente": fin if fin < len(datos) else None,
            }
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8819), Api) as servidor:
        print("http://127.0.0.1:8819/remesas · Ctrl+C para cerrar", flush=True)
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            pass
