"""Genera dos negocios ficticios en una carpeta vacía. Solo requiere Python 3."""

import csv
import random
import sys
from pathlib import Path


def guardar(raiz, tabla, campos, filas):
    with (raiz / (tabla + ".csv")).open("w", encoding="utf8", newline="") as salida:
        escritor = csv.writer(salida, lineterminator="\n")
        escritor.writerow(campos.split())
        escritor.writerows(filas)


def brinco(raiz):
    rng = random.Random(83091)
    # Cada fila del catálogo usa soles enteros.
    catalogo = [
        (1, "Tornillo", "Pieza", 1, 1750, 100, 0),
        (2, "Rueda", "Pieza", 5, 310, 20, 0),
        (3, "Motor", "Pieza", 18, 136, 10, 0),
        (4, "Cable", "Pieza", 2, 510, 25, 0),
        (5, "Placa", "Pieza", 25, 145, 10, 0),
        (6, "Sensor", "Pieza", 11, 174, 8, 0),
        (7, "Panel", "Pieza", 8, 250, 12, 0),
        (8, "Bateria", "Pieza", 9, 142, 12, 0),
        (9, "Luz", "Pieza", 3, 285, 20, 0),
        (10, "Caja", "Pieza", 4, 190, 20, 0),
        (11, "Eje", "Modulo", 0, 0, 0, 0),
        (12, "Control", "Modulo", 0, 0, 0, 0),
        (13, "Traccion", "Modulo", 0, 0, 0, 0),
        (14, "Radar", "Modulo", 0, 0, 0, 0),
        (15, "Chasis", "Modulo", 0, 0, 0, 0),
        (21, "Rana", "Kit", 0, 0, 0, 169),
        (22, "Lince", "Kit", 0, 0, 0, 239),
        (23, "Buho", "Kit", 0, 0, 0, 139),
    ]
    piezas = {
        11: [(1, 2), (2, 2)],
        12: [(5, 1), (4, 2), (8, 1), (1, 2)],
        13: [(11, 1), (3, 1), (4, 1), (1, 2)],
        14: [(6, 1), (9, 2), (4, 1)],
        15: [(7, 2), (1, 4)],
        21: [(15, 1), (13, 1), (12, 1), (9, 1), (10, 1)],
        22: [(15, 1), (13, 2), (12, 1), (14, 1), (10, 1)],
        23: [(12, 1), (14, 2), (7, 1), (1, 2), (10, 1)],
    }
    guardar(raiz, "articulos", "id_item nombre clase costo stock paquete precio", catalogo)
    guardar(
        raiz,
        "montaje",
        "padre hijo cantidad",
        [(p, h, n) for p in piezas for h, n in piezas[p]],
    )
    encargos = []
    for i in range(1, 97):
        dia = 1 + (i - 1) // 8
        encargos.append(
            (
                i,
                dia,
                rng.choice([21, 21, 22, 23]),
                rng.randint(1, 4),
                rng.choice(["Colegio", "Web"]),
                rng.choice(["Firme"] * 7 + ["Anulado"]),
            )
        )
    rng.shuffle(encargos)
    guardar(raiz, "encargos", "id_encargo dia id_kit unidades canal estado", encargos)


def prisma(raiz):
    rng = random.Random(83092)
    visitas, opiniones = [], []
    for fase, modalidad, total, respuestas, altas in [
        ("Antes", "Guiada", 1800, 1440, 1224),
        ("Antes", "Libre", 600, 300, 150),
        ("Ahora", "Guiada", 600, 480, 432),
        ("Ahora", "Libre", 1800, 900, 540),
    ]:
        notas = [rng.choice([4, 5]) for _ in range(altas)]
        notas += [rng.choice([1, 2, 3]) for _ in range(respuestas - altas)]
        notas += [0] * (total - respuestas)
        rng.shuffle(notas)
        for nota in notas:
            v = len(visitas) + 1
            dia = rng.randint(1, 28) + (28 if fase == "Ahora" else 0)
            sala = rng.choice(["Oceano", "Espacio", "Bosque", "Luz"])
            visitas.append((v, dia, fase, modalidad, sala))
            if nota == 0 and rng.random() > 0.13:
                continue
            minuto = rng.randint(10, 120)
            if nota == 0 or rng.random() < 0.22:
                previo = rng.randint(1, 5) if nota == 0 else (2 if nota >= 4 else 5)
                opiniones.append(
                    (
                        len(opiniones) + 1,
                        v,
                        minuto - rng.choice([0, 1, 2, 4]),
                        previo,
                        "Enviada",
                    )
                )
            opiniones.append(
                (len(opiniones) + 1, v, minuto, nota, "Enviada" if nota else "Retirada")
            )
    rng.shuffle(visitas)
    rng.shuffle(opiniones)
    guardar(raiz, "visitas", "id_visita dia fase modalidad sala", visitas)
    guardar(raiz, "opiniones", "id_opinion id_visita minuto nota estado", opiniones)


if __name__ == "__main__":
    destino = Path(sys.argv[1] if len(sys.argv) > 1 else "datos_nuevos_08")
    destino.mkdir(parents=True, exist_ok=False)
    brinco(destino)
    prisma(destino)
