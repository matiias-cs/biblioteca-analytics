"""API de entrenamiento de Repara. Solo GET en la interfaz de bucle local."""

import argparse
import csv
import json
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qs, urlsplit

CASOS = ("normal", "pausa", "ocupado", "ciclo", "esquema", "hueco")
DATOS = Path(__file__).resolve().parents[2] / "datos" / "csv_16"


def crear(escenario, puerto):
    if escenario not in CASOS:
        raise ValueError(escenario)
    with (DATOS / "capturas_rp.csv").open(encoding="utf8", newline="") as f:
        items = list(csv.DictReader(f))
    for item in items:
        for k in ("evento", "lote", "orden", "rev"):
            item[k] = int(item[k])
    items.sort(key=lambda x: x["evento"])
    paginas = [items[i : i + 30] for i in range(0, len(items), 30)]
    cursores = [""] + [f"rp-{(i * 83 + 7) % 997:03}" for i in range(1, len(paginas))]
    intentos = [0] * len(paginas)

    class Servicio(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def responder(self, codigo, objeto):
            cuerpo = json.dumps(objeto, ensure_ascii=False).encode("utf8")
            self.send_response(codigo)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(cuerpo)))
            if codigo == 429:
                self.send_header("Retry-After", "1")
            self.end_headers()
            self.wfile.write(cuerpo)

        def do_GET(self):
            u = urlsplit(self.path)
            if u.path != "/v1/ordenes":
                return self.responder(
                    404, {"error": "Ruta desconocida. Prueba /v1/ordenes"}
                )
            query = parse_qs(u.query, keep_blank_values=True)
            tokens = query.get("cursor", [""])
            if set(query) - {"cursor"} or len(tokens) != 1 or tokens[0] not in cursores:
                return self.responder(400, {"error": "Cursor o parametro incorrecto"})
            i = cursores.index(tokens[0])
            intentos[i] += 1
            if escenario == "pausa" and i == 2 and intentos[i] == 1:
                return self.responder(429, {"error": "Espera y repite el mismo cursor"})
            if escenario == "ocupado" and i == 2:
                return self.responder(503, {"error": "Servicio temporalmente ocupado"})
            filas = [x.copy() for x in paginas[i]]
            sig = cursores[i + 1] if i + 1 < len(paginas) else None
            if escenario == "ciclo" and i == 3:
                sig = cursores[i]
            if escenario == "esquema" and i == 4:
                filas[0]["duracion"] = filas[0].pop("min_txt")
            if escenario == "hueco" and i == 7:
                filas.pop()
            self.responder(
                200,
                {
                    "pagina": i + 1,
                    "total": len(items),
                    "items": filas,
                    "siguiente": sig,
                },
            )

    return HTTPServer(("127.0.0.1", puerto), Servicio)


@contextmanager
def laboratorio(escenario="normal"):
    """Arranca un servidor temporal y lo cierra al salir del bloque with."""
    with crear(escenario, 0) as servidor:
        hilo = Thread(
            target=servidor.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True
        )
        hilo.start()
        try:
            yield f"http://127.0.0.1:{servidor.server_port}/v1/ordenes"
        finally:
            servidor.shutdown()
            hilo.join()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--escenario", default="normal", choices=CASOS)
    parser.add_argument("--puerto", type=int, default=8765)
    args = parser.parse_args()
    with crear(args.escenario, args.puerto) as api:
        print(
            f"Repara · {args.escenario} · http://127.0.0.1:{api.server_port}/v1/ordenes"
        )
        print("Pulsa Ctrl+C para cerrar.")
        try:
            api.serve_forever()
        except KeyboardInterrupt:
            pass
